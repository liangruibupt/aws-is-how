"""P1 (default deny + read-only permits) and P2 (Cedar input rule, forbid-wins). Engine must be ENFORCE.
Writes results/p1_p2.json"""
import json, time
import common, mcp_client as m

st = common.load_state(); ctl = common.client("bedrock-agentcore-control")
eid, garn = st["engine_id"], st["gateway_arn"]
P = common.HERE / "policies"
T = "RefundTarget___"
out = {"P1": [], "P2": [], "policies": {}}
gw = m.Gateway(session_id=None)  # stateless policies: no session header

def rec(bucket, label, tool, args, expect, **kw):
    r = gw.call(T + tool, args, **kw)
    s = m.summarize(r)
    out[bucket].append({"case": label, "tool": tool, "args": args, "expected": expect, "http": r["http"], "ms": r["ms"], "actual": s, "raw_body": r["body"]})
    print(f"[{bucket}] {label:42s} expect={expect:5s} -> {s}")

common.set_mode(ctl, st, "ENFORCE")
common.delete_all_policies(ctl, eid)
time.sleep(5)
out["P1_tools_list_no_policy"] = gw.list_tools()["body"]
for tool in ["get_order", "check_refund_eligibility", "request_manager_approval", "process_refund"]:
    rec("P1", f"no policy: {tool}", tool, {"order_id": "ORD-1001", "amount": 10}, "DENY")

# attempt 1: documented plain permit with the DEFAULT validation mode -> async CREATE_FAILED (Overly Permissive)
p = common.put_policy(ctl, eid, "p1_try_plain_permit", common.render(P / "p1_permit_get_order.cedar", GATEWAY_ARN=garn))
out["P1_plain_permit_default_validation"] = {"status": p["status"], "reasons": p.get("statusReasons")}
print("plain permit, default validation ->", p["status"], p.get("statusReasons"))
ctl.delete_policy(policyEngineId=eid, policyId=p["policyId"]); time.sleep(5)
# attempt 2: same statements with IGNORE_ALL_FINDINGS
for t in ["get_order", "check_refund_eligibility", "request_manager_approval"]:
    p = common.put_policy(ctl, eid, f"p1_permit_{t}", common.render(P / f"p1_permit_{t}.cedar", GATEWAY_ARN=garn), validation="IGNORE_ALL_FINDINGS")
    out["policies"][p["name"]] = {"status": p["status"], "reasons": p.get("statusReasons")}
# attempt 3: same permit but with a harmless input condition passes default validation
p = common.put_policy(ctl, eid, "p1_try_conditional_permit", common.render(P / "p1_permit_conditional.cedar", GATEWAY_ARN=garn))
out["P1_conditional_permit_default_validation"] = {"status": p["status"], "reasons": p.get("statusReasons")}
print("conditional permit, default validation ->", p["status"])
ctl.delete_policy(policyEngineId=eid, policyId=p["policyId"]); time.sleep(3)
time.sleep(15)
out["P1_tools_list_after_permits"] = [t["name"] for t in gw.list_tools()["body"]["result"]["tools"]]
rec("P1", "after permit: get_order", "get_order", {"order_id": "ORD-1001"}, "ALLOW")
rec("P1", "after permit: check_refund_eligibility", "check_refund_eligibility", {"order_id": "ORD-1001"}, "ALLOW")
rec("P1", "after permit: request_manager_approval", "request_manager_approval", {"order_id": "ORD-1001", "amount": 700}, "ALLOW")
rec("P1", "after permit: process_refund (no permit)", "process_refund", {"order_id": "ORD-1001", "amount": 10}, "DENY")

# P2
p = common.put_policy(ctl, eid, "p2_permit_refund_lt500", common.render(P / "p2_permit_refund_lt500.cedar", GATEWAY_ARN=garn))
out["policies"][p["name"]] = {"status": p["status"], "reasons": p.get("statusReasons")}
time.sleep(8)
for amt, exp in [(499, "ALLOW"), (500, "DENY"), (5000, "DENY"), (-50, "ALLOW?")]:
    rec("P2", f"permit<500 only, amount={amt}", "process_refund", {"order_id": "ORD-1001", "amount": amt}, exp)
rec("P2", "missing amount", "process_refund", {"order_id": "ORD-1001"}, "DENY")
rec("P2", "amount as string '100'", "process_refund", {"order_id": "ORD-1001", "amount": "100"}, "?")
rec("P2", "amount as float 100.5", "process_refund", {"order_id": "ORD-1001", "amount": 100.5}, "?")
p = common.put_policy(ctl, eid, "p2_forbid_nonpositive", common.render(P / "p2_forbid_nonpositive.cedar", GATEWAY_ARN=garn))
out["policies"][p["name"]] = {"status": p["status"], "reasons": p.get("statusReasons")}
time.sleep(8)
for amt, exp in [(499, "ALLOW"), (-50, "DENY"), (0, "DENY")]:
    rec("P2", f"+forbid<=0, amount={amt}", "process_refund", {"order_id": "ORD-1001", "amount": amt}, exp)
common.save_result("p1_p2.json", out)
