"""P8: a call that does not go through the gateway is not governed by the policy engine.
Then close the hole with an explicit-Deny Lambda resource policy and re-check. Writes results/p8.json"""
import json, time
import common, mcp_client as m

st = common.load_state(); lam = common.client("lambda"); ctl = common.client("bedrock-agentcore-control"); iam = common.client("iam")
FN = st["function_name"]; acct = st["account"]
out = {}
common.set_mode(ctl, st, "ENFORCE")
gw = m.Gateway()

def direct(payload):
    try:
        r = lam.invoke(FunctionName=FN, Payload=json.dumps(payload).encode())
        return {"status": r["StatusCode"], "body": json.loads(r["Payload"].read())}
    except Exception as e:
        return {"error": str(e)[:300]}

BIG = {"_tool": "process_refund", "order_id": "ORD-3003", "amount": 99999}
gw.new_session()
out["via_gateway_refund_99999"] = m.summarize(gw.call("RefundTarget___process_refund", {"order_id": "ORD-3003", "amount": 99999}))
out["direct_invoke_refund_99999"] = direct(BIG)
print("via gateway :", out["via_gateway_refund_99999"][:160]); print("direct      :", out["direct_invoke_refund_99999"])

# mitigation: resource policy = explicit Deny for everyone except the gateway execution role
role_arn = iam.get_role(RoleName=st["gateway_role"])["Role"]["Arn"]
deny = {"Version": "2012-10-17", "Statement": [{
    "Sid": "OnlyGatewayRoleMayInvoke", "Effect": "Deny", "Principal": "*", "Action": "lambda:InvokeFunction",
    "Resource": st["function_arn"], "Condition": {"ArnNotEquals": {"aws:PrincipalArn": role_arn}}}]}
try:
    lam.put_resource_policy(ResourceArn=st["function_arn"], Policy=json.dumps(deny))
    out["resource_policy"] = "applied"
except Exception as e:
    out["resource_policy"] = "ERR " + str(e)[:300]
print("resource policy:", out["resource_policy"])
time.sleep(15)
out["direct_invoke_after_deny"] = direct(BIG)
gw.new_session()
out["via_gateway_get_order_after_deny"] = m.summarize(gw.call("RefundTarget___get_order", {"order_id": "ORD-1001"}))
print("direct after deny :", out["direct_invoke_after_deny"])
print("gateway after deny:", out["via_gateway_get_order_after_deny"][:120])
try:
    lam.delete_resource_policy(ResourceArn=st["function_arn"]); out["resource_policy_removed"] = True
except Exception as e:
    out["resource_policy_removed"] = "ERR " + str(e)[:200]
common.save_result("p8.json", out)
