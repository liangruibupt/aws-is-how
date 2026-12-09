"""P6/P9: read what the policy engine emitted for the P6 windows (CloudWatch metrics + aws/spans). Writes results/p6_observed.json
Metrics lag by a few minutes; spans by ~1-2 min."""
import collections, datetime as dt, json, time
import common

st = common.load_state(); cw = common.client("cloudwatch"); logs = common.client("logs")
gid = st["gateway_id"]; eid = st["engine_id"]
calls = json.load(open(common.RESULTS / "p6_calls.json"))
iso = lambda s: dt.datetime.fromisoformat(s)
out = {"spans": {}, "metrics": {}, "span_attribute_keys": []}

# ---- spans
keys = set()
for label, w in calls["windows"].items():
    s, e = iso(w["start"]), iso(w["end"])
    evs, tok = [], None
    while True:
        kw = dict(logGroupName="aws/spans", startTime=int(s.timestamp() * 1000) - 5000, endTime=int(time.time() * 1000),
                  filterPattern='"%s"' % gid)
        if tok: kw["nextToken"] = tok
        r = logs.filter_log_events(**kw); evs += r["events"]; tok = r.get("nextToken")
        if not tok: break
    cnt = collections.Counter(); samples = []
    for ev in evs:
        j = json.loads(ev["message"]); a = j.get("attributes", {})
        t_span = j.get("startTimeUnixNano", 0) / 1e9
        if not (s.timestamp() - 2 <= t_span <= e.timestamp() + 2): continue   # bucket by span time (ingestion lags)
        if j["name"] == "AgentCore.Gateway.InvokeTool" and a.get("aws.agentcore.gateway.policy.mode") == "LOG_ONLY":
            # engine-level LOG_ONLY: the decision is made asynchronously and is NOT in the span; only the tool name + marker is
            cnt[("LOG_ONLY", a.get("aws.agentcore.policy.authorization_decision"), "InvokeTool span tool=" + str(a.get("tool.name")), "")] += 1
            continue
        if j["name"] != "AgentCore.Policy.AuthorizeAction" or a.get("aws.agentcore.policy.target_resource.id") != gid: continue
        keys |= set(k for k in a if "agentcore.policy" in k)
        key = (a.get("aws.agentcore.gateway.policy.mode"), a.get("aws.agentcore.policy.authorization_decision"),
               "LOG_ONLY_matched=" + ",".join(a.get("aws.agentcore.policy.log_only_matched_policies", []) or []) if a.get("aws.agentcore.policy.log_only_matched_policies") else "",
               "flips=" + ",".join(a.get("aws.agentcore.policy.log_only_decision_flipping_policies", []) or []) if a.get("aws.agentcore.policy.log_only_decision_flipping_policies") else "")
        cnt[key] += 1
        if len(samples) < 40 and (a.get("aws.agentcore.policy.log_only_matched_policies") or a.get("aws.agentcore.policy.authorization_decision") == "DENY"):
            samples.append({k: v for k, v in a.items() if "agentcore.policy" in k or k == "aws.agentcore.gateway.policy.mode"})
    out["spans"][label] = {"window": w, "n_spans": sum(cnt.values()), "by_mode_decision": {" | ".join(map(str, k)): v for k, v in cnt.items()}, "sample_attrs": samples[:6]}
    print(label, sum(cnt.values()), "spans")
    for k, v in cnt.most_common(): print("   ", v, k)
out["span_attribute_keys"] = sorted(keys)

# ---- metrics
lm = []
for pg in cw.get_paginator("list_metrics").paginate(Namespace="AWS/Bedrock-AgentCore", Dimensions=[{"Name": "TargetResource", "Value": gid}]):
    lm += pg["Metrics"]
allstart = min(iso(w["start"]) for w in calls["windows"].values()) - dt.timedelta(minutes=1)
allend = max(iso(w["end"]) for w in calls["windows"].values()) + dt.timedelta(minutes=1)
res = {}
for label, w in list(calls["windows"].items()) + [("ALL", {"start": allstart.isoformat(), "end": allend.isoformat()})]:
    s, e = iso(w["start"]) - dt.timedelta(minutes=1), iso(w["end"]) + dt.timedelta(minutes=1)
    rows = []
    for mt in lm:
        dims = {d["Name"]: d["Value"] for d in mt["Dimensions"]}
        if "Policy" in dims or "PolicyEngine" not in dims and mt["MetricName"] not in ("AllowDecisions", "DenyDecisions"): pass
        r = cw.get_metric_statistics(Namespace="AWS/Bedrock-AgentCore", MetricName=mt["MetricName"], Dimensions=mt["Dimensions"], StartTime=s, EndTime=e,
                                     Period=max(60, int((e - s).total_seconds() // 60 * 60) + 60), Statistics=["Sum", "SampleCount", "Maximum"])
        for p in r["Datapoints"]:
            rows.append({"metric": mt["MetricName"], "dims": dims, "sum": p["Sum"], "n": p["SampleCount"], "max": p["Maximum"]})
    res[label] = rows
out["metrics"] = res
names = sorted({r["metric"] for r in res["ALL"]})
print("metric names observed for this gateway:", names)
common.save_result("p6_observed.json", out)
for r in res["ALL"]:
    if r["metric"] in ("AllowDecisions", "DenyDecisions", "LogOnlyMatches", "LogOnlyDecisionFlips") and "Policy" not in r["dims"] and "PolicyEngine" in r["dims"] or r["metric"] in ("LogOnlyMatches","LogOnlyDecisionFlips"):
        print(r["metric"], {k: v for k, v in r["dims"].items() if k not in ("TargetResource", "PolicyEngine")}, "sum", r["sum"])
