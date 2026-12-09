"""P3 (temporal approval + count limit) and P4 (session invalidation, HTTP 409). Writes results/p3_p4.json
Starting state: p1/p2 policies from 01_calls.py (read-only permits, permit<500, forbid<=0)."""
import json, sys, time
import common, mcp_client as m

st = common.load_state(); ctl = common.client("bedrock-agentcore-control")
eid, garn = st["engine_id"], st["gateway_arn"]
P = common.HERE / "policies"; T = "RefundTarget___"
out = {"P3": [], "P4": [], "policies": {}}
gw = m.Gateway()
common.set_mode(ctl, st, "ENFORCE")

def pol(name, file, kind, validation="FAIL_ON_ANY_FINDINGS"):
    p = common.put_policy(ctl, eid, name, common.render(P / file, GATEWAY_ARN=garn), kind=kind, validation=validation)
    out["policies"][name] = {"status": p["status"], "reasons": p.get("statusReasons")}
    print("policy", name, p["status"], p.get("statusReasons") or "")
    return p

pol("p3_forbid_approval_over10000", "p3_forbid_approval_over10000.cedar", "cedar")
pol("p3_permit_approval_when_ok", "p3_permit_approval_when_ok.cedar", "cedar", "IGNORE_ALL_FINDINGS")
pol("p3_permit_refund_ge500_after_approval", "p3_permit_refund_ge500_after_approval.dw", "policy")
pol("p3_forbid_refund_over3", "p3_forbid_refund_over3.dw", "policy")
time.sleep(15)

def rec(case, tool, args, expect, bucket="P3", **kw):
    r = gw.call(T + tool, args, **kw); s = m.summarize(r)
    out[bucket].append({"case": case, "tool": tool, "args": args, "expected": expect, "http": r["http"], "ms": r["ms"], "actual": s, "raw_body": r["body"]})
    print(f"[{bucket}] {case:48s} exp={expect:5s} {s[:170]}")
    return r

def approval_id(r):
    try: return json.loads(r["body"]["result"]["content"][0]["text"])
    except Exception: return None

# S1 valid sequence (wait 2s for the response event to be recorded)
gw.new_session()
rec("S1 approval(ORD-2002,899)", "request_manager_approval", {"order_id": "ORD-2002", "amount": 899}, "ALLOW")
time.sleep(2)
rec("S1 refund(ORD-2002,899) after approval", "process_refund", {"order_id": "ORD-2002", "amount": 899}, "ALLOW")
# S1b back-to-back, no sleep
gw.new_session()
rec("S1b approval(ORD-2002,899)", "request_manager_approval", {"order_id": "ORD-2002", "amount": 899}, "ALLOW")
rec("S1b refund immediately (no sleep)", "process_refund", {"order_id": "ORD-2002", "amount": 899}, "ALLOW?")
# S2 no approval
gw.new_session()
rec("S2 refund(ORD-3003,5000) no approval", "process_refund", {"order_id": "ORD-3003", "amount": 5000}, "DENY")
# S3 approval for different order
gw.new_session()
rec("S3 approval(ORD-2002,899)", "request_manager_approval", {"order_id": "ORD-2002", "amount": 899}, "ALLOW")
time.sleep(2)
rec("S3 refund(ORD-3003,5000) other order", "process_refund", {"order_id": "ORD-3003", "amount": 5000}, "DENY")
# S4 approval itself denied
gw.new_session()
rec("S4 approval(ORD-3003,20000) forbidden", "request_manager_approval", {"order_id": "ORD-3003", "amount": 20000}, "DENY")
time.sleep(2)
rec("S4 refund(ORD-3003,20000) after denied approval", "process_refund", {"order_id": "ORD-3003", "amount": 20000}, "DENY")
# S5 no session header
rec("S5 refund without session header", "process_refund", {"order_id": "ORD-2002", "amount": 899}, "ERROR", session_id=None)
rec("S5b read-only get_order without header", "get_order", {"order_id": "ORD-1001"}, "ERROR?", session_id=None)
rec("S5c refund 100 (<500, non-temporal action?) w/o header", "process_refund", {"order_id": "ORD-1001", "amount": 100}, "ERROR?", session_id=None)
rec("S5d malformed session id (underscore)", "get_order", {"order_id": "ORD-1001"}, "400", session_id="bad_session_id!")
rec("S5e session id 129 chars", "get_order", {"order_id": "ORD-1001"}, "400", session_id="a" * 129)
# S6 new session = empty history
s_old = gw.session_id
gw.new_session()
rec("S6 NEW session refund(ORD-2002,899)", "process_refund", {"order_id": "ORD-2002", "amount": 899}, "DENY")
# S7 count limit
gw.new_session()
for i in range(1, 6):
    rec(f"S7 refund #{i} (100)", "process_refund", {"order_id": "ORD-1001", "amount": 100}, "ALLOW" if i <= 3 else "DENY")
    time.sleep(1.5)
# S8 gap: approval amount not correlated
gw.new_session()
rec("S8 approval(ORD-3003, 600)", "request_manager_approval", {"order_id": "ORD-3003", "amount": 600}, "ALLOW")
time.sleep(2)
rec("S8 refund(ORD-3003, 5000) > approved amount", "process_refund", {"order_id": "ORD-3003", "amount": 5000}, "ALLOW (gap)")
# S9 different caller same session id is isolated - not testable with one principal; skip

# P4: invalidate an open session by updating a temporal policy
gw.new_session()
rec("P4 approval(ORD-2002,899) in session A", "request_manager_approval", {"order_id": "ORD-2002", "amount": 899}, "ALLOW", bucket="P4")
time.sleep(2)
rec("P4 refund before policy update", "process_refund", {"order_id": "ORD-2002", "amount": 899}, "ALLOW", bucket="P4")
sess_a = gw.session_id
t0 = time.time()
pol("p3_forbid_refund_over3", "p3_forbid_refund_over3.dw", "policy")   # re-put same statement -> update
out["P4_update_seconds"] = round(time.time() - t0, 1)
time.sleep(10)
rec("P4 refund in session A after temporal update", "process_refund", {"order_id": "ORD-2002", "amount": 899}, "409", bucket="P4")
rec("P4 read-only get_order in session A after update", "get_order", {"order_id": "ORD-1001"}, "409?", bucket="P4")
rec("P4 same session retried", "process_refund", {"order_id": "ORD-2002", "amount": 899}, "409?", bucket="P4")
gw.new_session()
rec("P4 recovery: new session, refund w/o approval", "process_refund", {"order_id": "ORD-2002", "amount": 899}, "DENY", bucket="P4")
rec("P4 recovery: approval", "request_manager_approval", {"order_id": "ORD-2002", "amount": 899}, "ALLOW", bucket="P4")
time.sleep(2)
rec("P4 recovery: refund", "process_refund", {"order_id": "ORD-2002", "amount": 899}, "ALLOW", bucket="P4")
# updating a NON-temporal policy: does it invalidate?
pol("p2_forbid_nonpositive", "p2_forbid_nonpositive.cedar", "cedar")
time.sleep(10)
rec("P4 session B after updating a NON-temporal policy", "get_order", {"order_id": "ORD-1001"}, "OK?", bucket="P4")
common.save_result("p3_p4.json", out)
