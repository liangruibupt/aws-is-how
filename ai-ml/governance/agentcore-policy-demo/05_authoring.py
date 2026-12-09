"""P7: natural-language authoring + validation/analysis findings. Writes results/p7.json"""
import json, time
import common

st = common.load_state(); ctl = common.client("bedrock-agentcore-control")
eid, garn = st["engine_id"], st["gateway_arn"]
out = {"generation": [], "validation": []}
A = lambda t: f'AgentCore::Action::"RefundTarget___{t}"'
R = f'AgentCore::Gateway::"{garn}"'

def red(x): return json.loads(common.redact(x))

# ---------- (a) natural language generation
PROMPTS = [
    "Refunds over 500 need manager approval first",
    "Only allow process_refund when the amount is below 500 dollars",
    "Block the process_refund tool when the reason text contains a prompt injection attack",
]
for prompt in PROMPTS:
    t0 = time.time()
    try:
        g = ctl.start_policy_generation(policyEngineId=eid, name="gen_" + str(int(t0) % 100000), resource={"arn": garn}, content={"rawText": prompt})
    except Exception as e:
        out["generation"].append({"prompt": prompt, "error": str(e)}); print("ERR", prompt, e); continue
    gid = g["policyGenerationId"]
    while True:
        d = ctl.get_policy_generation(policyEngineId=eid, policyGenerationId=gid)
        if d["status"] not in ("GENERATING", "CREATING", "IN_PROGRESS"): break
        time.sleep(3)
    assets = ctl.list_policy_generation_assets(policyEngineId=eid, policyGenerationId=gid)
    rec = {"prompt": prompt, "status": d["status"], "seconds": round(time.time() - t0, 1), "get": {k: v for k, v in d.items() if k not in ("ResponseMetadata",)},
           "assets": {k: v for k, v in assets.items() if k != "ResponseMetadata"}}
    out["generation"].append(red(rec))
    if prompt == PROMPTS[0]: first = (gid, assets["policyGenerationAssets"][0]["policyGenerationAssetId"])
    print("---", prompt, d["status"], rec["seconds"], "s")
    for a in assets.get("policyGenerationAssets", []):
        print(json.dumps(a, default=str)[:900])

# ---------- (b)/(c) validation findings
def drop(name, eid=eid):
    for p in common.paged(ctl.list_policies, "policies", policyEngineId=eid):
        if p["name"] == name:
            ctl.delete_policy(policyEngineId=eid, policyId=p["policyId"])
    t0 = time.time()
    while any(p["name"] == name for p in common.paged(ctl.list_policies, "policies", policyEngineId=eid)) and time.time() - t0 < 120:
        time.sleep(2)


def try_policy(label, stmt, kind="cedar", mode="FAIL_ON_ANY_FINDINGS", eid=eid, tag="populated"):
    name = "p7_probe"
    drop(name, eid)
    definition = {"cedar": {"statement": stmt}} if kind == "cedar" else {"policy": {"statement": stmt}}
    try:
        pid = ctl.create_policy(policyEngineId=eid, name=name, definition=definition, validationMode=mode)["policyId"]
        p = common.wait_policy(ctl, eid, pid)
        rec = {"engine": tag, "case": label, "mode": mode, "sync_error": None, "status": p["status"], "reasons": p.get("statusReasons")}
        drop(name, eid)
    except Exception as e:
        rec = {"engine": tag, "case": label, "mode": mode, "sync_error": str(e)[:600], "status": None}
    out["validation"].append(red(rec)); print(label, "->", rec.get("sync_error") or (rec["status"], rec["reasons"]))

def battery(e_, t_):
    try_policy("always-allow, wildcard resource: permit(principal, action, resource);", "permit(principal, action, resource);", eid=e_, tag=t_)
    try_policy("wildcard action, specific gateway", f"permit(principal, action, resource == {R});", eid=e_, tag=t_)
    try_policy("plain permit on one tool (no condition)", f"permit(principal, action == {A('process_refund')}, resource == {R});", eid=e_, tag=t_)
    try_policy("always-true condition: when { true }", f"permit(principal, action == {A('process_refund')}, resource == {R}) when {{ true }};", eid=e_, tag=t_)
    try_policy("always-true tautology on input: amount < 5 || amount >= 5", f"permit(principal, action == {A('process_refund')}, resource == {R}) when {{ context.input.amount < 5 || context.input.amount >= 5 }};", eid=e_, tag=t_)
    try_policy("unreachable: amount < 0 && amount > 100", f"permit(principal, action == {A('process_refund')}, resource == {R}) when {{ context.input.amount < 0 && context.input.amount > 100 }};", eid=e_, tag=t_)
    try_policy("unreachable: when { false }", f"permit(principal, action == {A('process_refund')}, resource == {R}) when {{ false }};", eid=e_, tag=t_)
    try_policy("unreachable (IGNORE_ALL_FINDINGS)", f"permit(principal, action == {A('process_refund')}, resource == {R}) when {{ context.input.amount < 0 && context.input.amount > 100 }};", mode="IGNORE_ALL_FINDINGS", eid=e_, tag=t_)
    try_policy("wildcard resource (IGNORE_ALL_FINDINGS)", "permit(principal, action, resource);", mode="IGNORE_ALL_FINDINGS", eid=e_, tag=t_)
    try_policy("unknown tool name", f"permit(principal, action == AgentCore::Action::\"RefundTarget___nope\", resource == {R}) when {{ context.input.x < 1 }};", eid=e_, tag=t_)
    try_policy("unknown input field", f"permit(principal, action == {A('process_refund')}, resource == {R}) when {{ context.input.nonexistent < 1 }};", eid=e_, tag=t_)
    try_policy("type mismatch: amount like \"5*\"", f"permit(principal, action == {A('process_refund')}, resource == {R}) when {{ context.input.amount like \"5*\" }};", eid=e_, tag=t_)
    try_policy("forbid-all of one tool (overly restrictive)", f"forbid(principal, action == {A('process_refund')}, resource == {R});", eid=e_, tag=t_)
    try_policy("syntax error", f"permit(principal, action == {A('process_refund')}, resource == {R}) when {{ context.input.amount < }};", eid=e_, tag=t_)


battery(eid, "populated (has other policies)")
# same battery against an EMPTY engine (analysis findings are properties of the whole policy set)
empty = ctl.create_policy_engine(name="gvtest_pol_probe", tags=common.TAGS)
while ctl.get_policy_engine(policyEngineId=empty["policyEngineId"])["status"] != "ACTIVE": time.sleep(3)
try:
    battery(empty["policyEngineId"], "empty engine")
finally:
    ctl.delete_policy_engine(policyEngineId=empty["policyEngineId"])

# ---------- (a2) functional test of the generated "approval" policy as-is (no edits)
import mcp_client as m
gen_id, asset_id = first
common.set_mode(ctl, st, "ENFORCE")
out["generated_functional"] = []
r = ctl.create_policy(policyEngineId=eid, name="p7_generated_approval", validationMode="FAIL_ON_ANY_FINDINGS",
                      definition={"policyGeneration": {"policyGenerationId": gen_id, "policyGenerationAssetId": asset_id}})
p = common.wait_policy(ctl, eid, r["policyId"])
out["generated_policy_status"] = {"status": p["status"], "reasons": p.get("statusReasons"), "definition": red(p.get("definition"))}
print("generated policy as-is:", p["status"], p.get("statusReasons"))
permit = f"permit(principal, action == {A('process_refund')}, resource == {R}) when {{ context.input.amount >= 500 }};"
pp = common.put_policy(ctl, eid, "p7_permit_ge500", permit)
print("companion permit >=500:", pp["status"], pp.get("statusReasons"))
time.sleep(15)
gw = m.Gateway(); T = "RefundTarget___"
def rec2(case, tool, args, exp):
    x = gw.call(T + tool, args); s = m.summarize(x)
    out["generated_functional"].append({"case": case, "expected": exp, "http": x["http"], "actual": s}); print(f"[P7a] {case:40s} exp={exp:5s} {s[:170]}")
gw.new_session(); rec2("refund 700 w/o approval", "process_refund", {"order_id": "ORD-2002", "amount": 700}, "DENY")
gw.new_session(); rec2("approval(ORD-2002,700)", "request_manager_approval", {"order_id": "ORD-2002", "amount": 700}, "ALLOW"); time.sleep(2)
rec2("refund 700 after approval", "process_refund", {"order_id": "ORD-2002", "amount": 700}, "ALLOW")
rec2("refund 700 for OTHER order ORD-3003", "process_refund", {"order_id": "ORD-3003", "amount": 700}, "DENY")
gw.new_session(); rec2("refund 100 (<500) no approval", "process_refund", {"order_id": "ORD-1001", "amount": 100}, "ALLOW")
drop("p7_generated_approval"); drop("p7_permit_ge500")
common.save_result("p7.json", out)
