"""03_accuracy.py - T3: 12 questions, condition A (Claude + schema w/o descriptions + read-only Athena SQL) vs condition B (AgenticRetrieve).

Scoring rule (fixed before running): counts exact; money within 0.5% relative; default-risk rates within 0.001 absolute
(fraction; a percent figure is divided by 100); Q4 exact ordered list; Q6 loan_id exact AND amount within 0.5%.
Run: python 03_accuracy.py [--model us.anthropic.claude-sonnet-4-6] [--only A|B|C] (C = control: condition A + the rule text pasted in the prompt)
"""
import json, re, sys, time, argparse
from common import *

ap = argparse.ArgumentParser(); ap.add_argument("--model", default="us.anthropic.claude-sonnet-4-6"); ap.add_argument("--only", default="AB")
ap.add_argument("--tag", default=""); args = ap.parse_args()
st = load_state(); AID = st["agent_context_id"]; DB = st["db"]; WG = st["workgroup"]
gt = json.load(open(f"{RESULTS}/ground_truth.json"))
QIDS = [f"Q{i}" for i in range(1, 13)]
SUFFIX = " Put the final answer on the first line in the form `ANSWER: <value>` (a number without thousands separators, or for lists comma-separated values; for Q-type 'which loan' give `loan_id, amount`)."
sess = session(); br = sess.client("bedrock-runtime"); ath = sess.client("athena"); c = ctx()


# ---------------- parsing & scoring ----------------
def num(sv):
    m = re.search(r"(-?\d[\d,]*\.?\d*(?:e[+-]?\d+)?)\s*(%|k\b|mm\b|m\b|million|bn\b|b\b|billion|thousand)?", sv, re.I)
    if not m: return None
    x = float(m.group(1).replace(",", "")); u = (m.group(2) or "").lower()
    return x / 100 if u == "%" else x * {"k": 1e3, "thousand": 1e3, "m": 1e6, "mm": 1e6, "million": 1e6, "b": 1e9, "bn": 1e9, "billion": 1e9}.get(u, 1)


def first_answer(text):
    m = re.search(r"ANSWER:\s*(.+)", text or "")
    return m.group(1).strip().strip("*`") if m else None


def score(qid, ans):
    g = gt[qid]["answer"]
    if ans is None: return False
    if qid == "Q4":
        got = [x.strip().upper() for x in re.split(r"[,>;]| then ", ans) if x.strip()]
        return got[:3] == g
    if qid == "Q6":
        m = re.search(r"L\d{5}", ans); n = num(ans.split(",", 1)[-1]) if "," in ans else None
        return bool(m and m.group(0) == g["loan_id"] and n is not None and abs(n - g["amount"]) <= 0.005 * g["amount"])
    v = num(ans)
    if v is None: return False
    if qid in ("Q7", "Q8"):
        if v > 1: v /= 100  # percent given without % sign
        return abs(v - g) <= 0.001
    if qid in ("Q1", "Q3", "Q11", "Q12"): return abs(v - g) < 0.5
    return abs(v - g) <= 0.005 * abs(g)


# ---------------- condition A ----------------
SCHEMA = ("Athena database `ctxtest_loans`. Tables:\n"
  "ctxtest_loans(loan_id string, customer_id string, segment string, region string, amount double, status string, default_flag bigint, written_off_flag bigint, opened_date string)\n"
  "ctxtest_customers(customer_id string, name string, tier string, region string)\n")
SYS = ("You are a careful data analyst. You may only use the run_sql tool (read-only Athena/Trino SQL) to inspect the data. " + SCHEMA +
       "Answer the user's business question. Use at most 6 tool calls.")
TOOL = {"toolSpec": {"name": "run_sql", "description": "Run one read-only Athena SQL SELECT and return up to 50 rows.",
        "inputSchema": {"json": {"type": "object", "properties": {"sql": {"type": "string"}}, "required": ["sql"]}}}}


def run_sql(sql):
    if not re.match(r"\s*(select|with)\b", sql, re.I): return "ERROR: only SELECT/WITH allowed"
    qid = ath.start_query_execution(QueryString=sql, QueryExecutionContext={"Database": DB}, WorkGroup=WG)["QueryExecutionId"]
    for _ in range(60):
        q = ath.get_query_execution(QueryExecutionId=qid)["QueryExecution"]["Status"]
        if q["State"] in ("SUCCEEDED", "FAILED", "CANCELLED"): break
        time.sleep(1)
    if q["State"] != "SUCCEEDED": return f"ERROR: {q.get('StateChangeReason')}"
    rows = ath.get_query_results(QueryExecutionId=qid, MaxResults=51)["ResultSet"]["Rows"]
    return "\n".join(",".join(d.get("VarCharValue", "") for d in r["Data"]) for r in rows)


RULES_TXT = ("\nBusiness rules: (R1) average default risk = SUM(amount*default_flag)/SUM(amount), not AVG(default_flag). (R2) exposure = SUM(amount) over loans with written_off_flag=0. "
             "(R3) active customer = at least one loan with status='OPEN' and opened_date >= '2025-12-01' (reference date 2026-12-01).")


def cond_a(question, sys_extra=""):
    msgs = [{"role": "user", "content": [{"text": question + SUFFIX}]}]; tin = tout = calls = 0; sqls = []
    for _ in range(8):
        r = br.converse(modelId=args.model, system=[{"text": SYS + sys_extra}], messages=msgs, toolConfig={"tools": [TOOL]}, inferenceConfig={"maxTokens": 1500, "temperature": 0})
        tin += r["usage"]["inputTokens"]; tout += r["usage"]["outputTokens"]; calls += 1
        m = r["output"]["message"]; msgs.append(m)
        if r["stopReason"] != "tool_use":
            return "".join(b.get("text", "") for b in m["content"]), dict(model_calls=calls, in_tokens=tin, out_tokens=tout, sqls=sqls)
        res = []
        for b in m["content"]:
            if "toolUse" in b:
                sqls.append(b["toolUse"]["input"].get("sql")); res.append({"toolResult": {"toolUseId": b["toolUse"]["toolUseId"], "content": [{"text": run_sql(b["toolUse"]["input"]["sql"])}]}})
        msgs.append({"role": "user", "content": res})
    return "", dict(model_calls=calls, in_tokens=tin, out_tokens=tout, sqls=sqls, note="max turns")


def cond_c(question):
    return cond_a(question, RULES_TXT)


# ---------------- condition B ----------------
def cond_b(question):
    r = c.agentic_retrieve(agentContextId=AID, messages=[{"role": "USER", "content": question + SUFFIX}])
    return r.get("answer", ""), dict(n_retrieved=len(r.get("retrievedContext", [])), n_citations=len(r.get("citations", [])), headers={k: v for k, v in r["ResponseMetadata"]["HTTPHeaders"].items() if k.startswith("x-amz") and "request" not in k})


out = {"model": args.model, "started": now(), "tolerance": __doc__.split("\n")[3:6], "A": {}, "B": {}, "C": {}}
for cond, fn in (("A", cond_a), ("B", cond_b), ("C", cond_c)):
    if cond not in args.only: continue
    for q in QIDS:
        t = time.time()
        try: text, meta = fn(gt[q]["q"])
        except Exception as e: text, meta = "", {"error": redact(str(e))}
        dt = time.time() - t; ans = first_answer(text)
        out[cond][q] = dict(type=gt[q]["type"], rule=gt[q].get("rule"), truth=gt[q]["answer"], naive=gt[q].get("naive"), parsed=ans, correct=score(q, ans), seconds=round(dt, 1), meta=meta, full_text=text)
        print(cond, q, "OK " if out[cond][q]["correct"] else "BAD", ans, "| truth", gt[q]["answer"], f"{dt:.0f}s", flush=True)
for cond in "ABC":
    d = out[cond]
    if d:
        for ty in ("plain", "rule"):
            ks = [k for k in d if d[k]["type"] == ty]; out.setdefault("summary", {})[f"{cond}_{ty}"] = f"{sum(d[k]['correct'] for k in ks)}/{len(ks)}"
        out["summary"][f"{cond}_avg_seconds"] = round(sum(v["seconds"] for v in d.values()) / len(d), 1)
print(out.get("summary"))
save_result(f"t3_accuracy{args.tag}.json", out)
