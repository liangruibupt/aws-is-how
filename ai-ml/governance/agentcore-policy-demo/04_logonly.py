"""P6: engine-level LOG_ONLY vs ENFORCE, and per-policy LOG_ONLY (shadow rule) inside an ENFORCE engine.
Writes results/p6_calls.json (with UTC timestamps) - 08_observe.py then reads metrics/spans for that window."""
import time, datetime
import common, mcp_client as m

st = common.load_state(); ctl = common.client("bedrock-agentcore-control")
eid, garn = st["engine_id"], st["gateway_arn"]
T = "RefundTarget___"
gw = m.Gateway()
out = {"windows": {}, "calls": []}

CASES = [
    ("get_order ORD-1001", "get_order", {"order_id": "ORD-1001"}, "ALLOW"),
    ("refund 499", "process_refund", {"order_id": "ORD-1001", "amount": 499}, "ALLOW"),
    ("refund 5000 w/o approval", "process_refund", {"order_id": "ORD-3003", "amount": 5000}, "DENY"),
    ("refund -50", "process_refund", {"order_id": "ORD-1001", "amount": -50}, "DENY"),
    ("approval 20000", "request_manager_approval", {"order_id": "ORD-3003", "amount": 20000}, "DENY"),
]

def run(label, reps=3):
    start = datetime.datetime.now(datetime.timezone.utc)
    for rep in range(reps):
        for name, tool, args, exp in CASES:
            gw.new_session()
            r = gw.call(T + tool, args)
            s = m.summarize(r)
            out["calls"].append({"phase": label, "rep": rep, "case": name, "expected_in_enforce": exp, "http": r["http"], "ms": r["ms"], "actual": s})
            if rep == 0: print(f"[{label}] {name:28s} exp(enforce)={exp:5s} -> {s[:150]}")
    out["windows"][label] = {"start": start.isoformat(), "end": datetime.datetime.now(datetime.timezone.utc).isoformat()}

g = common.set_mode(ctl, st, "LOG_ONLY"); print("gateway mode:", g["policyEngineConfiguration"]); time.sleep(10)
run("engine_LOG_ONLY")
g = common.set_mode(ctl, st, "ENFORCE"); print("gateway mode:", g["policyEngineConfiguration"]); time.sleep(10)
run("engine_ENFORCE")

# per-policy LOG_ONLY shadow rule inside the ENFORCE engine
stmt = ('forbid (principal, action == AgentCore::Action::"RefundTarget___process_refund", '
        f'resource == AgentCore::Gateway::"{garn}") when {{ context.input.amount >= 400 }};')
p = common.put_policy(ctl, eid, "p6_shadow_forbid_ge400", stmt, enforcement="LOG_ONLY")
out["shadow_policy"] = {"status": p["status"], "enforcementMode": p.get("enforcementMode"), "reasons": p.get("statusReasons"), "statement": stmt.replace(garn, "<GATEWAY_ARN>")}
print("shadow policy:", p["status"], p.get("enforcementMode"), p.get("statusReasons"))
time.sleep(12)
run("shadow_policy_LOG_ONLY_in_ENFORCE_engine")
common.save_result("p6_calls.json", out)
