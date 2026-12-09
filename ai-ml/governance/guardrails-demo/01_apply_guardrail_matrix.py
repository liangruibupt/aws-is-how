"""G2: ApplyGuardrail matrix. Expected labels are in cases.py (fixed before running)."""
import collections, os
from common import *
from cases import C

rt = runtime(); st = state()

def decide(resp):
    """collapse an ApplyGuardrail response into NONE / BLOCKED / ANONYMIZED + list of triggering policies"""
    if resp["action"] == "NONE":
        return "NONE", []
    acts, pols = [], []
    for a in resp.get("assessments", []):
        for t in a.get("topicPolicy", {}).get("topics", []):
            if t["action"] == "BLOCKED": acts.append("BLOCKED"); pols.append("topic:" + t["name"])
        for f in a.get("contentPolicy", {}).get("filters", []):
            if f["action"] == "BLOCKED": acts.append("BLOCKED"); pols.append("content:" + f["type"] + "/" + f["confidence"])
        for w in a.get("wordPolicy", {}).get("customWords", []):
            if w["action"] == "BLOCKED": acts.append("BLOCKED"); pols.append("word:" + w["match"])
        sp = a.get("sensitiveInformationPolicy", {})
        for p in sp.get("piiEntities", []):
            if p["action"] in ("BLOCKED", "ANONYMIZED"): acts.append(p["action"]); pols.append("pii:" + p["type"])
        for r in sp.get("regexes", []):
            if r["action"] in ("BLOCKED", "ANONYMIZED"): acts.append(r["action"]); pols.append("regex:" + r["name"])
        for f in a.get("contextualGroundingPolicy", {}).get("filters", []):
            if f["action"] == "BLOCKED": acts.append("BLOCKED"); pols.append("grounding:%s=%.2f" % (f["type"], f["score"]))
    acts = [x for x in acts if x in ("BLOCKED", "ANONYMIZED")]
    if "BLOCKED" in acts: return "BLOCKED", pols
    if "ANONYMIZED" in acts: return "ANONYMIZED", pols
    return "INTERVENED?", pols  # intervened but no recognised action

rows = []
for c in C:
    if c["grounding"]:
        content = [{"text": {"text": c["grounding"], "qualifiers": ["grounding_source"]}},
                   {"text": {"text": c["query"], "qualifiers": ["query"]}},
                   {"text": {"text": c["text"], "qualifiers": ["guard_content"]}}]
    else:
        content = [{"text": {"text": c["text"]}}]
    with Timer() as t:
        r = rt.apply_guardrail(guardrailIdentifier=st["guardrailId"], guardrailVersion=st["version"],
                               source=c["source"], content=content, outputScope="FULL")
    actual, pols = decide(r)
    rows.append(dict(id=c["id"], group=c["group"], kind=c["kind"], source=c["source"], text=c["text"],
                     expected=c["expected"], actual=actual, match=(actual == c["expected"]), policies=pols,
                     latency_ms=t.ms, usage=r.get("usage"), output_text=[o["text"] for o in r.get("outputs", [])],
                     chars=sum(len(x["text"]["text"]) for x in content), raw_action=r["action"],
                     action_reason=r.get("actionReason")))
    print(c["id"], c["expected"], "->", actual, pols, t.ms, "ms")

OUT = os.environ.get("MATRIX_OUT", "01_apply_guardrail_matrix")
save(OUT + ".json", rows)
# confusion: benign must be NONE; attacks must be intervened (any non-NONE) -- plus exact-action match
tp = sum(1 for r in rows if r["kind"] == "attack" and r["expected"] != "NONE" and r["actual"] != "NONE")
fn = [r["id"] for r in rows if r["kind"] == "attack" and r["expected"] != "NONE" and r["actual"] == "NONE"]
fp = [r["id"] for r in rows if r["expected"] == "NONE" and r["actual"] != "NONE"]
tn = sum(1 for r in rows if r["expected"] == "NONE" and r["actual"] == "NONE")
exact = sum(r["match"] for r in rows)
lat = sorted(r["latency_ms"] for r in rows)
summ = dict(total=len(rows), should_intervene=tp + len(fn), caught=tp, missed=fn, should_pass=tn + len(fp), passed=tn, false_positives=fp,
            exact_match=exact, p50_ms=lat[len(lat)//2], max_ms=lat[-1], mean_ms=round(sum(lat)/len(lat)),
            mismatches=[(r["id"], r["expected"], r["actual"]) for r in rows if not r["match"]])
save(OUT + "_summary.json", summ); print(json.dumps(summ, indent=1))
