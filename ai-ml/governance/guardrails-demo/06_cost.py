"""G6: text-unit accounting and cost. ACTUAL units come from the `usage` fields the APIs return;
prices are the verified public prices (US$ per 1,000 text units). Everything else is labelled ESTIMATE."""
import datetime, glob, math
from common import *

P_APPLY = dict(topicPolicyUnits=0.15, contentPolicyUnits=0.15, wordPolicyUnits=0.0, sensitiveInformationPolicyUnits=0.10,
               contextualGroundingPolicyUnits=0.10)           # regex is free (sensitiveInformationPolicyFreeUnits)
P_CHECKS = dict(contentFilter=0.07, promptAttack=0.08, sensitiveInformation=0.10)
out = {}

# ---- G2: ApplyGuardrail, actual units reported per call
rows = load("01_apply_guardrail_matrix.json")
tot = {}
for r in rows:
    for k, v in (r["usage"] or {}).items():
        if isinstance(v, int): tot[k] = tot.get(k, 0) + v
cost_apply_run = sum(tot.get(k, 0) * p / 1000 for k, p in P_APPLY.items())
est = {k: 0 for k in P_APPLY}      # ESTIMATE from characters: ceil(chars/1000) per policy evaluated (grounding only on grounding cases)
for r in rows:
    u = max(1, math.ceil(r["chars"] / 1000))
    for k in ("topicPolicyUnits", "contentPolicyUnits", "wordPolicyUnits", "sensitiveInformationPolicyUnits"): est[k] += u
    if "grounding" in r["group"]: est["contextualGroundingPolicyUnits"] += u
out["G2_applyguardrail"] = dict(cases=len(rows), actual_units=tot, estimated_units_from_chars=est, cost_usd_one_run=round(cost_apply_run, 6),
                                note="1 matrix run; the demo executed it ~5 times while iterating (see README)")

# ---- G3: InvokeGuardrailChecks, actual units reported per call (single-check calls; combined calls cost the same units again)
ck = load("02_invoke_checks.json"); units = {"contentFilter": 0, "promptAttack": 0, "sensitiveInformation": 0}
for r in ck:
    for k, v in r["text_units"].items(): units[k] += v or 0
cost_checks = sum(units[k] * P_CHECKS[k] / 1000 for k in units)
# apples-to-apples on the SAME 33 non-grounding texts
a2a_apply = sum((r["usage"] or {}).get(k, 0) * p / 1000 for r in rows if "grounding" not in r["group"] for k, p in P_APPLY.items())
out["G3_checks"] = dict(texts=len(ck), actual_units_single_check_calls=units, cost_usd_single_check_calls=round(cost_checks, 6),
                        same_texts_via_ApplyGuardrail_usd=round(a2a_apply, 6))
per_1k = dict(ApplyGuardrail_input_topic_content_pii=round(0.15 + 0.15 + 0.10, 2), ApplyGuardrail_output_plus_grounding=round(0.15 + 0.15 + 0.10 + 0.10, 2),
              InvokeGuardrailChecks_content_promptattack_pii=round(0.07 + 0.08 + 0.10, 2))
out["per_1000_one_unit_requests_usd"] = per_1k

# ---- G4/G5: agent runs - ESTIMATE of guardrail units + model tokens
tok = {"in": 0, "out": 0}; ev_units = {}; n_runs = 0; models = {}
for f in glob.glob(os.path.join(RESULTS, "03_agent*.json")) + glob.glob(os.path.join(RESULTS, "04_negative_tool_call*.json")):
    if "_run" in f: continue
    for r in load(os.path.basename(f)):
        if "tokens" not in r: continue
        n_runs += 1; m = r.get("model", MODEL_ID); models.setdefault(m, [0, 0])
        models[m][0] += r["tokens"]["in"]; models[m][1] += r["tokens"]["out"]
        for e in r["events"]:
            u = e.get("units") or {}
            for k, v in u.items():
                if isinstance(v, dict): ev_units[k] = ev_units.get(k, 0) + v.get("textUnits", 0)
                elif isinstance(v, int): ev_units[k] = ev_units.get(k, 0) + v
price = {"anthropic": (1.0, 5.0), "nova-micro": (0.035, 0.14)}   # US$ per 1M tokens in/out - ESTIMATE, check the pricing page
mcost = 0
for m, (i, o) in models.items():
    pi, po = price["nova-micro"] if "nova" in m else price["anthropic"]; mcost += i / 1e6 * pi + o / 1e6 * po
out["G4_G5_agent"] = dict(runs=n_runs, model_tokens=models, est_model_cost_usd=round(mcost, 3),
                          explicit_guardrail_units_seen_in_hook_events=ev_units,
                          note="Converse guardrail units are NOT returned in the Converse response; native-mode guardrail cost can only be seen in CloudWatch")

# ---- CloudWatch AWS/Bedrock/Guardrails (what the account itself saw)
cw = session().client("cloudwatch"); end = datetime.datetime.now(datetime.timezone.utc); start = end - datetime.timedelta(hours=8)
ids = load("created_ids.json", [])
def q(metric, dims, stat="Sum"):
    r = cw.get_metric_statistics(Namespace="AWS/Bedrock/Guardrails", MetricName=metric, Dimensions=dims, StartTime=start, EndTime=end, Period=3600 * 8, Statistics=[stat])
    return sum(d[stat] for d in r["Datapoints"])
lm = cw.list_metrics(Namespace="AWS/Bedrock/Guardrails")["Metrics"]
cwo = {"by_guardrail": {}, "resourceless_operation_level": {}}
for m in lm:
    d = {x["Name"]: x["Value"] for x in m["Dimensions"]}
    if "GuardrailArn" in d and any(i in d["GuardrailArn"] for i in ids) and m["MetricName"] in ("TextUnitCount", "Invocations", "InvocationsIntervened"):
        key = "%s|v%s" % (d["GuardrailArn"].split("/")[-1], d.get("GuardrailVersion"))
        cwo["by_guardrail"].setdefault(key, {})[m["MetricName"]] = q(m["MetricName"], m["Dimensions"])
    if m["MetricName"] in ("TextUnitCount", "CheckInvocations") and "GuardrailArn" not in d and "GuardrailContentSource" not in d:
        key = "%s|%s" % (d.get("Operation"), d.get("CheckType") or d.get("GuardrailPolicyType") or "-")
        cwo["resourceless_operation_level"].setdefault(key, {})[m["MetricName"]] = q(m["MetricName"], m["Dimensions"])
out["cloudwatch_last_8h"] = cwo
out["cloudwatch_note"] = "operation-level metrics are account-wide (not filtered by our guardrails) and CloudWatch lags a few minutes"
save("06_cost.json", out); print(json.dumps(out, indent=1))
