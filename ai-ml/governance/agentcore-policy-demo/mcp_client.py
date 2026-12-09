"""Tiny SigV4 JSON-RPC MCP client for an AgentCore Gateway (AWS_IAM inbound auth). No LLM involved."""
import json, time, uuid, requests
from botocore.auth import SigV4Auth
from botocore.awsrequest import AWSRequest
import common

SESSION_HDR = "x-amzn-bedrock-agentcore-policy-session-id"

class Gateway:
    def __init__(self, url=None, session_id="auto"):
        st = common.load_state()
        self.url = url or st["gateway_url"]
        self.creds = common.session().get_credentials().get_frozen_credentials()
        self.session_id = str(uuid.uuid4()) if session_id == "auto" else session_id
        self.n = 0

    def new_session(self):
        self.session_id = str(uuid.uuid4()); return self.session_id

    def raw(self, payload, session_id="__default__", extra_headers=None):
        body = json.dumps(payload)
        h = {"Content-Type": "application/json", "Accept": "application/json"}
        sid = self.session_id if session_id == "__default__" else session_id
        if sid: h[SESSION_HDR] = sid
        h.update(extra_headers or {})
        req = AWSRequest(method="POST", url=self.url, data=body, headers=h)
        SigV4Auth(self.creds, "bedrock-agentcore", common.REGION).add_auth(req)
        t0 = time.perf_counter()
        r = requests.post(self.url, data=body, headers=dict(req.headers), timeout=60)
        dt = (time.perf_counter() - t0) * 1000
        try: j = r.json()
        except Exception: j = {"_text": r.text[:500]}
        return {"http": r.status_code, "ms": round(dt, 1), "body": j, "amzn_request_id": r.headers.get("x-amzn-requestid")}

    def call(self, tool, args=None, **kw):
        self.n += 1
        return self.raw({"jsonrpc": "2.0", "id": self.n, "method": "tools/call",
                         "params": {"name": tool, "arguments": args or {}}}, **kw)

    def list_tools(self, **kw):
        self.n += 1
        return self.raw({"jsonrpc": "2.0", "id": self.n, "method": "tools/list"}, **kw)

def summarize(r):
    """Compact verdict: ALLOW / DENY(code,msg) / ERROR."""
    b = r["body"]
    if "error" in b:
        return f"HTTP {r['http']} JSONRPC-ERR {b['error'].get('code')} {str(b['error'].get('message'))[:140]}"
    res = b.get("result", {})
    txt = ""
    try: txt = res["content"][0]["text"][:160]
    except Exception: txt = json.dumps(res)[:160]
    return f"HTTP {r['http']} {'isError ' if res.get('isError') else 'OK '}{txt}"
