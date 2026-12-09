"""P9: per-call latency with / without policy evaluation (n=20 each, sequential) + request counting + cost.
Configs: A no engine attached | B ENFORCE, plain Cedar only | C B + temporal policy (session header) | D C + guardrail forbid.
Same call each time: process_refund(order, 100, reason=benign). Writes results/p9_latency.json"""
import datetime as dt, json, statistics, time
import common, mcp_client as m

st = common.load_state(); ctl = common.client("bedrock-agentcore-control"); logs = common.client("logs")
eid, garn, gid = st["engine_id"], st["gateway_arn"], st["gateway_id"]
P = common.HERE / "policies"; T = "RefundTarget___"
N = 20
ARGS = {"order_id": "ORD-1001", "amount": 100, "reason": "Item arrived damaged, please refund."}
out = {"configs": {}, "n": N}
gw = m.Gateway()

def detach():
    g = ctl.get_gateway(gatewayIdentifier=gid)
    kw = {k: g[k] for k in ("name", "roleArn", "protocolType", "authorizerType") if k in g}
    for k in ("protocolConfiguration", "authorizerConfiguration", "exceptionLevel", "description"):
        if g.get(k): kw[k] = g[k]
    ctl.update_gateway(gatewayIdentifier=gid, **kw)   # policyEngineConfiguration omitted
    t0 = time.time()
    while time.time() - t0 < 120:
        g = ctl.get_gateway(gatewayIdentifier=gid)
        if g["status"] == "READY": break
        time.sleep(3)
    return g.get("policyEngineConfiguration")

def pol(name, file, kind, validation="FAIL_ON_ANY_FINDINGS"):
    p = common.put_policy(ctl, eid, name, common.render(P / file, GATEWAY_ARN=garn), kind=kind, validation=validation)
    assert p["status"] == "ACTIVE", p

def measure(label, header):
    ms, res = [], []
    t0 = dt.datetime.now(dt.timezone.utc)
    for i in range(N):
        gw.session_id = m.uuid.uuid4().hex[:8] + "-" + m.uuid.uuid4().hex[:8] if header else None
        r = gw.call(T + "process_refund", ARGS)
        ms.append(r["ms"]); res.append(m.summarize(r)[:60])
        time.sleep(0.2)
    t1 = dt.datetime.now(dt.timezone.utc)
    ok = sum(1 for x in res if "JSONRPC-ERR" not in x)
    srt = sorted(ms)
    out["configs"][label] = {"n": N, "median_ms": round(statistics.median(ms), 1), "p95_ms": srt[int(0.95 * N) - 1], "min_ms": srt[0], "max_ms": srt[-1],
                              "allowed": ok, "start": t0.isoformat(), "end": t1.isoformat(), "sample_result": res[0]}
    print(label, out["configs"][label])

# clean slate for the policy set
common.delete_all_policies(ctl, eid); time.sleep(5)
print("A: detach engine ->", detach()); time.sleep(10)
measure("A_no_engine", False)

pol("p2_permit_refund_lt500", "p2_permit_refund_lt500.cedar", "cedar")
pol("p2_forbid_nonpositive", "p2_forbid_nonpositive.cedar", "cedar")
g = common.set_mode(ctl, st, "ENFORCE"); time.sleep(20)
measure("B_enforce_cedar_only", False)

pol("p3_forbid_refund_over3", "p3_forbid_refund_over3.dw", "policy")
time.sleep(15)
measure("C_enforce_plus_temporal", True)

pol("p5a_forbid_prompt_attack_reason", "p5a_forbid_prompt_attack_reason.dw", "policy")
time.sleep(15)
measure("D_enforce_plus_temporal_plus_guardrail", True)

# gateway-side numbers from spans (overhead_latency_ms = gateway time excluding the target)
time.sleep(150)
for label, c in out["configs"].items():
    s, e = dt.datetime.fromisoformat(c["start"]), dt.datetime.fromisoformat(c["end"])
    vals, tok = [], None
    while True:
        kw = dict(logGroupName="aws/spans", startTime=int(s.timestamp() * 1000) - 5000, endTime=int(time.time() * 1000), filterPattern='"AgentCore.Gateway.InvokeTool" "%s"' % gid)
        if tok: kw["nextToken"] = tok
        r = logs.filter_log_events(**kw); tok = r.get("nextToken")
        for ev in r["events"]:
            j = json.loads(ev["message"]); a = j["attributes"]
            ts = j["startTimeUnixNano"] / 1e9
            if j["name"] == "AgentCore.Gateway.InvokeTool" and s.timestamp() - 2 <= ts <= e.timestamp() + 2:
                vals.append((a.get("overhead_latency_ms"), a.get("latency_ms"), a.get("execute_tool_latency_ms"), a.get("aws.cost.total")))
        if not tok: break
    if vals:
        ov = [v[0] for v in vals if v[0] is not None]; tl = [v[1] for v in vals if v[1] is not None]
        c["gateway_span"] = {"n_spans": len(vals), "overhead_ms_median": statistics.median(ov) if ov else None,
                              "overhead_ms_p95": sorted(ov)[max(0, int(0.95 * len(ov)) - 1)] if ov else None,
                              "latency_ms_median": statistics.median(tl) if tl else None, "cost_total_per_call_usd": vals[0][3]}
    print(label, c.get("gateway_span"))

# calls -> cost
total_calls = N * 4
out["cost_model"] = {"calls_in_this_script": total_calls, "policy_price_per_auth_usd": 0.000025,
                     "auth_requests_in_B_C_D": N * 3, "policy_cost_usd_B_C_D": N * 3 * 0.000025,
                     "per_1M_auth_requests_usd": 25.0}
common.save_result("p9_latency.json", out)
