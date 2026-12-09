"""Shared helpers. No account IDs / secrets are stored in the repo.
Runtime state (ids, ARNs) lives in $GVPOL_STATE (default ~/.cache/gvtest-pol/state.json), outside the repo."""
import json, os, re, time, pathlib, boto3
from botocore.config import Config

PREFIX = "gvtest-pol"
REGION = "us-east-1"
TAGS = {"Project": "governance-demo"}
HERE = pathlib.Path(__file__).parent
RESULTS = HERE / "results"
STATE_FILE = pathlib.Path(os.environ.get("GVPOL_STATE", os.path.expanduser("~/.cache/gvtest-pol/state.json")))
CFG = Config(region_name=REGION, connect_timeout=10, read_timeout=30, retries={"max_attempts": 3})

def session():
    return boto3.Session(profile_name=os.environ.get("AWS_PROFILE", "global_ruiliang_ada"), region_name=REGION)

def client(name):
    return session().client(name, config=CFG)

def load_state():
    return json.loads(STATE_FILE.read_text()) if STATE_FILE.exists() else {}

def save_state(s):
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    STATE_FILE.write_text(json.dumps(s, indent=2))

def redact(obj):
    """Replace 12-digit account IDs so results can be committed to a public repo."""
    t = json.dumps(obj, default=str, indent=2, ensure_ascii=False)
    return re.sub(r"(?<!\d)\d{12}(?!\d)", "ACCOUNT", t)

def save_result(name, obj):
    RESULTS.mkdir(exist_ok=True)
    (RESULTS / name).write_text(redact(obj) + "\n")

def paged(fn, key, **kw):
    """AgentCore control-plane list_* calls return 10 items per page (!) - always follow nextToken."""
    items, tok = [], None
    while True:
        r = fn(**kw, **({"nextToken": tok} if tok else {}))
        items += r.get(key, [])
        tok = r.get("nextToken")
        if not tok: return items


def render(path, **kw):
    """Load a policy file; {{GATEWAY_ARN}} etc. are substituted. Cedar/Dogwood comment lines (//) are stripped."""
    txt = pathlib.Path(path).read_text()
    for k, v in kw.items():
        txt = txt.replace("{{%s}}" % k, v)
    return "\n".join(l for l in txt.splitlines() if not l.strip().startswith("//")).strip()

def wait_policy(ctl, eid, pid, timeout=240):
    t0 = time.time()
    while time.time() - t0 < timeout:
        p = ctl.get_policy(policyEngineId=eid, policyId=pid)
        if p["status"] not in ("CREATING", "UPDATING", "DELETING"):
            return p
        time.sleep(3)
    raise TimeoutError("policy wait")

def put_policy(ctl, eid, name, statement, kind="cedar", validation="FAIL_ON_ANY_FINDINGS", enforcement=None):
    """Create (or update if exists) a policy and wait for terminal state. Returns the get_policy dict.
    kind: 'cedar' -> definition.cedar.statement ; 'policy' -> definition.policy.statement (Dogwood/temporal, guardrails)."""
    definition = {"cedar": {"statement": statement}} if kind == "cedar" else {"policy": {"statement": statement}}
    existing = {p["name"]: p for p in paged(ctl.list_policies, "policies", policyEngineId=eid)}
    kw = {}
    if enforcement: kw["enforcementMode"] = enforcement
    if name in existing:
        pid = existing[name]["policyId"]
        ctl.update_policy(policyEngineId=eid, policyId=pid, definition=definition, validationMode=validation, **kw)
    else:
        pid = ctl.create_policy(policyEngineId=eid, name=name, definition=definition, validationMode=validation, **kw)["policyId"]
    return wait_policy(ctl, eid, pid)

def delete_all_policies(ctl, eid):
    for p in paged(ctl.list_policies, "policies", policyEngineId=eid):
        ctl.delete_policy(policyEngineId=eid, policyId=p["policyId"])
    t0 = time.time()
    while paged(ctl.list_policies, "policies", policyEngineId=eid) and time.time() - t0 < 180:
        time.sleep(3)

def set_mode(ctl, st, mode):
    g = ctl.get_gateway(gatewayIdentifier=st["gateway_id"])
    kw = {k: g[k] for k in ("name", "roleArn", "protocolType", "authorizerType") if k in g}
    for k in ("protocolConfiguration", "authorizerConfiguration", "exceptionLevel", "description"):
        if g.get(k): kw[k] = g[k]
    ctl.update_gateway(gatewayIdentifier=st["gateway_id"], policyEngineConfiguration={"arn": st["engine_arn"], "mode": mode}, **kw)
    t0 = time.time()
    while time.time() - t0 < 180:
        g = ctl.get_gateway(gatewayIdentifier=st["gateway_id"])
        if g["status"] == "READY" and g.get("policyEngineConfiguration", {}).get("mode") == mode:
            return g
        time.sleep(3)
    raise TimeoutError("gateway mode")
