"""05b_puttrace.py - T5 add-on: PutTrace retry with the accessControlConfig the first error asked for."""
import json
from common import *
st = load_state(); c = ctx(); out = {}
doc = json.dumps({"messages": [{"role": "user", "content": [{"text": "How many active customers?"}]}, {"role": "assistant", "content": [{"text": "50 active customers."}]}]}).encode()
for fmt, acl in (("BEDROCK_CONVERSE", {"accessControlList": [{"access": "ALLOW", "principalId": "*", "principalType": "USER"}]}),):
    try:
        r = c.put_trace(format=fmt, traceDocuments=[doc], agentContextArns=[st["agent_context_arn"]], accessControlConfig=acl); out[fmt] = strip_meta(r)
    except Exception as e:
        out[fmt] = {"error": redact(str(e))}
print(redact(json.dumps(out, default=str))); save_result("t5_puttrace.json", out)
