"""P5/P9: guardrail scores + GuardrailLatency from CloudWatch metrics and spans (last 6h). Writes results/p5_observed.json"""
import datetime as dt, json, time
import common
st = common.load_state(); cw = common.client("cloudwatch"); logs = common.client("logs")
gid = st["gateway_id"]; e = dt.datetime.now(dt.timezone.utc); s = e - dt.timedelta(hours=6)
out = {"metrics": [], "span_samples": []}
lm = []
for pg in cw.get_paginator("list_metrics").paginate(Namespace="AWS/Bedrock-AgentCore", Dimensions=[{"Name": "TargetResource", "Value": gid}]):
    lm += pg["Metrics"]
for mt in lm:
    if mt["MetricName"] in ("ConfidenceScore", "ConfidenceThreshold", "GuardrailLatency", "SuppressOutputs", "TemporalLatency"):
        r = cw.get_metric_statistics(Namespace="AWS/Bedrock-AgentCore", MetricName=mt["MetricName"], Dimensions=mt["Dimensions"], StartTime=s, EndTime=e, Period=21600,
                                     Statistics=["Sum", "SampleCount", "Maximum", "Average"])
        for p in r["Datapoints"]:
            out["metrics"].append({"metric": mt["MetricName"], "dims": {d["Name"]: d["Value"] for d in mt["Dimensions"] if d["Name"] not in ("TargetResource", "PolicyEngine")},
                                   "n": p["SampleCount"], "avg": round(p["Average"], 2), "max": p["Maximum"], "sum": p["Sum"]})
tok = None; seen = 0
while seen < 3:
    kw = dict(logGroupName="aws/spans", startTime=int(s.timestamp() * 1000), filterPattern='"aws.agentcore.policy.guardrails" "%s"' % gid)
    if tok: kw["nextToken"] = tok
    r = logs.filter_log_events(**kw); tok = r.get("nextToken")
    for ev in r["events"]:
        a = json.loads(ev["message"])["attributes"]
        out["span_samples"].append({k: v for k, v in a.items() if "guardrails" in k or k in ("aws.agentcore.policy.authorization_decision", "aws.agentcore.policy.authorization_reason")}); seen += 1
        if seen >= 3: break
    if not tok: break
common.save_result("p5_observed.json", out)
for m in sorted(out["metrics"], key=lambda x: x["metric"])[:40]: print(m)
for x in out["span_samples"]: print(json.dumps(x)[:500])
