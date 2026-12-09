"""Deploy the demo stack (idempotent). All names start with gvtest-pol-.
Usage: python 00_deploy.py [--no-guardrail-perm]
Runtime ids live in the state file outside the repo (see common.py)."""
import io, json, sys, time, zipfile
import common
from common import PREFIX, REGION, TAGS

iam, lam, logs = common.client("iam"), common.client("lambda"), common.client("logs")
ctl = common.client("bedrock-agentcore-control")
acct = common.session().client("sts", config=common.CFG).get_caller_identity()["Account"]
st = common.load_state(); st["account"] = acct
tags_iam = [{"Key": k, "Value": v} for k, v in TAGS.items()]
FN, LROLE, GROLE = f"{PREFIX}-refund-tools", f"{PREFIX}-lambda-role", f"{PREFIX}-gateway-role"
ENGINE, GW, TARGET = "gvtest_pol_engine", f"{PREFIX}-gw", "RefundTarget"


def role(name, trust):
    try:
        iam.create_role(RoleName=name, AssumeRolePolicyDocument=json.dumps(trust), Tags=tags_iam)
    except iam.exceptions.EntityAlreadyExistsException:
        iam.update_assume_role_policy(RoleName=name, PolicyDocument=json.dumps(trust))
    return iam.get_role(RoleName=name)["Role"]["Arn"]


# 1) Lambda (least privilege: only its own log group)
lrole = role(LROLE, {"Version": "2012-10-17", "Statement": [{"Effect": "Allow", "Principal": {"Service": "lambda.amazonaws.com"}, "Action": "sts:AssumeRole"}]})
iam.put_role_policy(RoleName=LROLE, PolicyName="logs", PolicyDocument=json.dumps({"Version": "2012-10-17", "Statement": [{
    "Effect": "Allow", "Action": ["logs:CreateLogGroup", "logs:CreateLogStream", "logs:PutLogEvents"],
    "Resource": f"arn:aws:logs:{REGION}:{acct}:log-group:/aws/lambda/{FN}*"}]}))
buf = io.BytesIO()
with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
    z.write(common.HERE / "lambda" / "handler.py", "handler.py")
time.sleep(10)
try:
    lam.create_function(FunctionName=FN, Runtime="python3.12", Role=lrole, Handler="handler.handler",
                        Code={"ZipFile": buf.getvalue()}, Timeout=10, MemorySize=128, Tags=TAGS)
except lam.exceptions.ResourceConflictException:
    lam.update_function_code(FunctionName=FN, ZipFile=buf.getvalue())
lam.get_waiter("function_active_v2").wait(FunctionName=FN)
fn_arn = lam.get_function_configuration(FunctionName=FN)["FunctionArn"]
st.update(function_name=FN, function_arn=fn_arn)

# 2) Policy engine
eng = {e["name"]: e for e in common.paged(ctl.list_policy_engines, "policyEngines")}
e = eng[ENGINE] if ENGINE in eng else ctl.create_policy_engine(name=ENGINE, description="gvtest-pol demo", tags=TAGS)
st.update(engine_id=e["policyEngineId"], engine_arn=e["policyEngineArn"])
while ctl.get_policy_engine(policyEngineId=st["engine_id"])["status"] != "ACTIVE":
    time.sleep(3)

# 3) Gateway execution role
grole = role(GROLE, {"Version": "2012-10-17", "Statement": [{"Effect": "Allow", "Principal": {"Service": "bedrock-agentcore.amazonaws.com"}, "Action": "sts:AssumeRole",
    "Condition": {"StringEquals": {"aws:SourceAccount": acct}, "ArnLike": {"aws:SourceArn": f"arn:aws:bedrock-agentcore:{REGION}:{acct}:*"}}}]})
stm = [
    {"Sid": "PolicyEngineGet", "Effect": "Allow", "Action": "bedrock-agentcore:GetPolicyEngine", "Resource": st["engine_arn"]},
    {"Sid": "PolicyEngineAuthorize", "Effect": "Allow", "Action": ["bedrock-agentcore:AuthorizeAction", "bedrock-agentcore:PartiallyAuthorizeActions"],
     "Resource": [st["engine_arn"], f"arn:aws:bedrock-agentcore:{REGION}:{acct}:gateway/{GW}-*"]},
    {"Sid": "InvokeOurLambdaOnly", "Effect": "Allow", "Action": "lambda:InvokeFunction", "Resource": fn_arn},
    {"Sid": "TemporalWAT", "Effect": "Allow", "Action": "bedrock-agentcore:GetWorkloadAccessToken", "Resource": [
        f"arn:aws:bedrock-agentcore:{REGION}:{acct}:workload-identity-directory/default",
        f"arn:aws:bedrock-agentcore:{REGION}:{acct}:workload-identity-directory/default/workload-identity/{GW}-*"]},
]
if "--no-guardrail-perm" not in sys.argv:
    stm.append({"Sid": "Guardrails", "Effect": "Allow", "Action": "bedrock:InvokeGuardrailChecks", "Resource": "*"})
iam.put_role_policy(RoleName=GROLE, PolicyName="gateway", PolicyDocument=json.dumps({"Version": "2012-10-17", "Statement": stm}))
st["gateway_role"] = GROLE
time.sleep(10)

# 4) Gateway: AWS_IAM inbound (NOT public), engine attached in ENFORCE
gws = {g["name"]: g for g in common.paged(ctl.list_gateways, "items")}
if GW in gws:
    gid = gws[GW]["gatewayId"]
else:
    gid = ctl.create_gateway(name=GW, roleArn=grole, protocolType="MCP", authorizerType="AWS_IAM", tags=TAGS,
                             description="gvtest-pol demo gateway (AWS_IAM)",
                             policyEngineConfiguration={"arn": st["engine_arn"], "mode": "ENFORCE"})["gatewayId"]
while True:
    g = ctl.get_gateway(gatewayIdentifier=gid)
    if g["status"] in ("READY", "FAILED"):
        break
    time.sleep(3)
assert g["status"] == "READY", g
assert g["authorizerType"] == "AWS_IAM", "gateway must not be unauthenticated"
st.update(gateway_id=gid, gateway_arn=g["gatewayArn"], gateway_url=g["gatewayUrl"])

# 5) Target with inline tool schema
tools = json.load(open(common.HERE / "lambda" / "tools.json"))
tg = {t["name"]: t for t in common.paged(ctl.list_gateway_targets, "items", gatewayIdentifier=gid)}
if TARGET not in tg:
    tid = ctl.create_gateway_target(gatewayIdentifier=gid, name=TARGET,
        targetConfiguration={"mcp": {"lambda": {"lambdaArn": fn_arn, "toolSchema": {"inlinePayload": tools}}}},
        credentialProviderConfigurations=[{"credentialProviderType": "GATEWAY_IAM_ROLE"}])["targetId"]
else:
    tid = tg[TARGET]["targetId"]
while True:
    t = ctl.get_gateway_target(gatewayIdentifier=gid, targetId=tid)
    if t["status"] in ("READY", "FAILED", "UPDATE_UNSUCCESSFUL", "CREATE_UNSUCCESSFUL"):
        break
    time.sleep(3)
print("target", t["status"], t.get("statusReasons"))
st["target_id"] = tid

# 6) Application logs -> CloudWatch (vended logs); Greenlight needs these later
LG = f"/aws/vendedlogs/{PREFIX}-gateway"
try:
    logs.create_log_group(logGroupName=LG, tags=TAGS)
except logs.exceptions.ResourceAlreadyExistsException:
    pass
logs.put_retention_policy(logGroupName=LG, retentionInDays=3)
lg_arn = logs.describe_log_groups(logGroupNamePrefix=LG)["logGroups"][0]["arn"].removesuffix(":*")
src = f"{PREFIX}-gw-app-logs"
logs.put_delivery_source(name=src, resourceArn=g["gatewayArn"], logType="APPLICATION_LOGS")
dst = logs.put_delivery_destination(name=f"{PREFIX}-dest", deliveryDestinationConfiguration={"destinationResourceArn": lg_arn}, outputFormat="json")["deliveryDestination"]
try:
    d = logs.create_delivery(deliverySourceName=src, deliveryDestinationArn=dst["arn"], tags=TAGS)["delivery"]["id"]
except logs.exceptions.ConflictException:
    d = [x for x in logs.describe_deliveries()["deliveries"] if x["deliverySourceName"] == src][0]["id"]
st.update(log_group=LG, delivery_source=src, delivery_destination=f"{PREFIX}-dest", delivery_id=d)

# 7) Traces -> X-Ray -> aws/spans (policy decisions, guardrail scores and LOG_ONLY matches appear ONLY as spans/metrics, not in app logs).
#    Requires CloudWatch Transaction Search to be enabled in the account (xray get-trace-segment-destination == CloudWatchLogs).
tsrc = f"{PREFIX}-gw-traces"
logs.put_delivery_source(name=tsrc, resourceArn=g["gatewayArn"], logType="TRACES")
xd = logs.put_delivery_destination(name=f"{PREFIX}-xray-dest", deliveryDestinationType="XRAY")["deliveryDestination"]
try:
    td = logs.create_delivery(deliverySourceName=tsrc, deliveryDestinationArn=xd["arn"], tags=TAGS)["delivery"]["id"]
except logs.exceptions.ConflictException:
    td = [x for x in logs.describe_deliveries()["deliveries"] if x["deliverySourceName"] == tsrc][0]["id"]
st.update(trace_source=tsrc, trace_delivery_id=td)
common.save_state(st)
print(common.redact(st))
