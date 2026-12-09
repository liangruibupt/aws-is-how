"""Delete EVERYTHING named gvtest-pol-* / gvtest_pol_* created by this demo, then verify nothing is left."""
import time
import common
from common import PREFIX

ctl = common.client("bedrock-agentcore-control"); iam = common.client("iam")
lam = common.client("lambda"); logs = common.client("logs")
left = []


def pages(client, op, key, **kw):
    """Always paginate: iam/logs/lambda list calls truncate silently (100/50 items)."""
    out = []
    for pg in client.get_paginator(op).paginate(**kw):
        out += pg[key]
    return out


def step(label, fn):
    try:
        fn(); print("ok  ", label)
    except Exception as e:
        m = str(e)
        if any(x in m for x in ("NotFound", "ResourceNotFound", "NoSuchEntity", "does not exist")):
            print("gone", label)
        else:
            print("FAIL", label, m[:200]); left.append(label)


for g in common.paged(ctl.list_gateways, "items"):
    if not g["name"].startswith(PREFIX):
        continue
    gid = g["gatewayId"]
    for t in common.paged(ctl.list_gateway_targets, "items", gatewayIdentifier=gid):
        step("target " + t["name"], lambda t=t: ctl.delete_gateway_target(gatewayIdentifier=gid, targetId=t["targetId"]))
    t0 = time.time()
    while common.paged(ctl.list_gateway_targets, "items", gatewayIdentifier=gid) and time.time() - t0 < 120:
        time.sleep(3)
    step("gateway " + g["name"], lambda: ctl.delete_gateway(gatewayIdentifier=gid))
    t0 = time.time()
    while time.time() - t0 < 120:
        try:
            ctl.get_gateway(gatewayIdentifier=gid); time.sleep(3)
        except Exception:
            break
for e in common.paged(ctl.list_policy_engines, "policyEngines"):
    if not e["name"].startswith("gvtest_pol"):
        continue
    eid = e["policyEngineId"]
    step("policies of " + e["name"], lambda: common.delete_all_policies(ctl, eid))
    t0 = time.time()
    while True:
        try:
            ctl.delete_policy_engine(policyEngineId=eid); print("ok    engine"); break
        except Exception as ex:
            if time.time() - t0 > 180:
                print("FAIL engine", str(ex)[:200]); left.append("engine"); break
            time.sleep(5)
for d in pages(logs, "describe_deliveries", "deliveries"):
    if d["deliverySourceName"].startswith(PREFIX):
        step("delivery " + d["id"], lambda d=d: logs.delete_delivery(id=d["id"]))
for s in pages(logs, "describe_delivery_sources", "deliverySources"):
    if s["name"].startswith(PREFIX):
        step("delivery source " + s["name"], lambda s=s: logs.delete_delivery_source(name=s["name"]))
for s in pages(logs, "describe_delivery_destinations", "deliveryDestinations"):
    if s["name"].startswith(PREFIX):
        step("delivery dest " + s["name"], lambda s=s: logs.delete_delivery_destination(name=s["name"]))
for lg in pages(logs, "describe_log_groups", "logGroups", logGroupNamePrefix="/aws/vendedlogs/"):
    if PREFIX in lg["logGroupName"]:
        step("loggroup " + lg["logGroupName"], lambda lg=lg: logs.delete_log_group(logGroupName=lg["logGroupName"]))
for lg in pages(logs, "describe_log_groups", "logGroups", logGroupNamePrefix="/aws/lambda/" + PREFIX):
    step("loggroup " + lg["logGroupName"], lambda lg=lg: logs.delete_log_group(logGroupName=lg["logGroupName"]))
for f in pages(lam, "list_functions", "Functions"):
    if f["FunctionName"].startswith(PREFIX):
        step("lambda " + f["FunctionName"], lambda f=f: lam.delete_function(FunctionName=f["FunctionName"]))
for r in pages(iam, "list_roles", "Roles"):
    if not r["RoleName"].startswith(PREFIX):
        continue
    n = r["RoleName"]
    for p in iam.list_role_policies(RoleName=n)["PolicyNames"]:
        iam.delete_role_policy(RoleName=n, PolicyName=p)
    for p in iam.list_attached_role_policies(RoleName=n)["AttachedPolicies"]:
        iam.detach_role_policy(RoleName=n, PolicyArn=p["PolicyArn"])
    step("role " + n, lambda n=n: iam.delete_role(RoleName=n))

rest = []
rest += [g["name"] for g in common.paged(ctl.list_gateways, "items") if g["name"].startswith(PREFIX)]
rest += [e["name"] for e in common.paged(ctl.list_policy_engines, "policyEngines") if e["name"].startswith("gvtest_pol")]
rest += [f["FunctionName"] for f in pages(lam, "list_functions", "Functions") if f["FunctionName"].startswith(PREFIX)]
rest += [r["RoleName"] for r in pages(iam, "list_roles", "Roles") if r["RoleName"].startswith(PREFIX)]
rest += [lg["logGroupName"] for lg in pages(logs, "describe_log_groups", "logGroups") if PREFIX in lg["logGroupName"]]
rest += [s["name"] for s in pages(logs, "describe_delivery_sources", "deliverySources") if s["name"].startswith(PREFIX)]
print("REMAINING:", rest or "none")
common.save_result("cleanup.json", {"remaining": rest, "failures": left})
