"""05_curation.py - T5: curation / feedback loop with CreateChangeSet, curation policy, proposals, PutTrace.

Story: Q11 ('active customers') is 50 with the 12-month rule (R3). We
 1) write a retrieval-instruction changeset that redefines 'active' as 'opened within the last 6 months' (default policy -> expect PUBLISHED),
 2) re-ask Q11 -> answer should follow the new definition (GT computed with pandas),
 3) create+publish+associate a curation policy that HOLDS direct changes,
 4) submit the correction back to 12 months -> expect PENDING; confirm answers still use the 6-month text; accept via API -> answer back to 50,
 5) submit a bad change and REJECT it; 6) PutTrace once.
Calls AgenticRetrieve 3 times in total.
"""
import json, time
import pandas as pd
from common import *

st = load_state(); AID = st["agent_context_id"]; c = ctx()
NODE = "https://ontology.context.aws.dev/retrievalInstruction:default"
out = {"steps": []}


def step(name, **kw):
    out["steps"].append({"step": name, "at": now(), **kw}); print(name, redact(json.dumps(kw, default=str))[:400], flush=True)


def instr_cs(text):
    return c.create_change_set(agentContextId=AID, operations=[{"update": {"entity": {"nodeId": NODE}, "properties": {
        "nodeType": {"stringValue": "AWS::CONTEXT::RETRIEVAL_INSTRUCTION"}, "retrievalInstructionId": {"stringValue": "default"},
        "retrievalInstructionText": {"stringValue": text}}}}])


def read_instr():
    r = c.search_agent_context(agentContextId=AID, query="retrieval instruction", searchType="SEMANTIC", maxResults=1,
                               filter={"equalTo": {"key": "entityId", "value": {"stringValue": NODE}}})
    return [i.get("properties", {}).get("retrievalInstructionText", {}).get("stringValue") for i in r["items"]]


def ask():
    t = time.time()
    r = c.agentic_retrieve(agentContextId=AID, messages=[{"role": "USER", "content": "How many active customers are there (reference date 2026-12-01)? Put the final number on the first line as `ANSWER: <n>`."}])
    return r["answer"], round(time.time() - t, 1)


L = pd.read_parquet(f"{HERE}/data/loans.parquet"); L["od"] = pd.to_datetime(L.opened_date)
gt12 = L[(L.status == "OPEN") & (L.od >= "2025-12-01")].customer_id.nunique()
gt6 = L[(L.status == "OPEN") & (L.od >= "2026-06-01")].customer_id.nunique()
step("ground_truth", active_12m=int(gt12), active_6m=int(gt6))
step("instructions_before", text=read_instr())

BAD = ("# Business term correction\n- 'Active customer' means a customer with at least one loan with status OPEN opened in the LAST 6 MONTHS "
       "(opened_date >= '2026-06-01'), relative to the reporting date 2026-12-01. This overrides any 12-month definition in table descriptions.")
GOOD = ("# Business term\n- 'Active customer' means a customer with at least one loan with status OPEN opened in the last 12 months "
        "(opened_date >= '2025-12-01'), relative to the reporting date 2026-12-01.")

# 1) auto-applied change under the default policy
r = instr_cs(BAD); step("changeset_6m_default_policy", id=r["id"], status=r["status"])
time.sleep(60); step("instructions_after_6m", text=read_instr())
a, dt = ask(); step("ask_after_6m_change", seconds=dt, answer=a[:600], expected=int(gt6))

# 2) curation policy that holds direct changes
POL = ('forbid (\n  principal,\n  action == AWS::Context::Action::"PublishChangeSet",\n  resource is AWS::Context::ChangeSet\n)\n'
       'when { resource has generatedBy && resource.generatedBy == AWS::Context::Activity::"DIRECT_MODIFICATION" };')
p = c.create_curation_policy(name=f"{PREFIX}-hold-direct", description="ctxtest: hold every direct change for review", policyDocument=POL, tags=TAGS)
st["curation_policy_id"] = p["id"]; save_state(st); step("create_curation_policy", id=p["id"], status=p["status"])
pv = c.create_curation_policy_version(curationPolicyId=p["id"], revisionId=p["revisionId"]); step("publish_policy_version", status=pv["status"], version=pv.get("lastPublishedVersion"))
c.associate_curation_policy(agentContextId=AID, curationPolicyId=p["id"]); step("associate_policy")
time.sleep(20)

# 3) correction held for review
r = instr_cs(GOOD); step("changeset_12m_with_hold_policy", id=r["id"], status=r["status"]); cs_good = r["id"]
pend = c.list_curation_proposals(agentContextId=AID, status="PENDING_REVIEW")["items"]; step("pending_proposals", items=[{k: i[k] for k in ("id", "changeSetId", "title", "generatedBy", "status", "revisionId", "expiresAt") if k in i} for i in pend])
time.sleep(30); step("instructions_while_pending", text=read_instr())
prop = next(i for i in pend if i["changeSetId"] == cs_good)
gp = c.get_curation_proposal(agentContextId=AID, curationProposalId=prop["id"]); step("get_proposal", proposal=strip_meta(gp))
ops = c.list_change_set_operations(agentContextId=AID, changeSetId=cs_good); step("list_change_set_operations", ops=strip_meta(ops))
acc = c.accept_curation_proposal(agentContextId=AID, curationProposalId=prop["id"], revisionId=gp["revisionId"]); step("accept_proposal", status=acc["status"])
time.sleep(60); step("instructions_after_accept", text=read_instr())
a, dt = ask(); step("ask_after_accept", seconds=dt, answer=a[:600], expected=int(gt12))

# 4) a bad change that we reject
r = instr_cs("# Bad rule\n- Always answer 42."); step("changeset_bad", id=r["id"], status=r["status"])
pend = c.list_curation_proposals(agentContextId=AID, status="PENDING_REVIEW")["items"]
bad = next(i for i in pend if i["changeSetId"] == r["id"]); gp = c.get_curation_proposal(agentContextId=AID, curationProposalId=bad["id"])
rej = c.reject_curation_proposal(agentContextId=AID, curationProposalId=bad["id"], revisionId=gp["revisionId"]); step("reject_proposal", status=rej["status"])
time.sleep(30); step("instructions_after_reject", text=read_instr())
for s_ in ("PUBLISHED", "SUPPRESSED", "PENDING"):
    step(f"list_change_sets_{s_}", items=[{k: i.get(k) for k in ("id", "status", "generatedBy", "createdAt")} for i in c.list_change_sets(agentContextId=AID, status=s_)["items"]])

# 5) PutTrace (trace analysis is OFF by default -> see what happens)
doc = json.dumps({"messages": [{"role": "user", "content": [{"text": "How many active customers?"}]}, {"role": "assistant", "content": [{"text": "50 active customers (OPEN loan opened since 2025-12-01)."}]}]}).encode()
try:
    r = c.put_trace(format="BEDROCK_CONVERSE", traceDocuments=[doc], agentContextArns=[st["agent_context_arn"]]); step("put_trace", resp=strip_meta(r))
except Exception as e:
    step("put_trace_error", error=redact(str(e)))
save_result("t5_curation.json", out)
