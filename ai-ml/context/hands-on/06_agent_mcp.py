"""06_agent_mcp.py - T7: a plain Bedrock Converse agent whose tools are the Context MCP tools (via the T2 SigV4 client).

The agent only gets 3 tools (SearchAgentContext, ExecuteSql, AgenticRetrieve) and one rule-dependent question (Q12).
"""
import asyncio, json, time
from common import *
from mcp_sigv4 import open_session, list_all_tools, call

st = load_state(); AID = st["agent_context_id"]; MODEL = "us.anthropic.claude-sonnet-4-6"
br = session().client("bedrock-runtime"); gt = json.load(open(f"{RESULTS}/ground_truth.json"))
Q = gt["Q12"]["q"]; WANT = ["context___SearchAgentContext", "context___ExecuteSql", "context___AgenticRetrieve"]


async def main():
    creds = session().get_credentials().get_frozen_credentials()
    async with open_session(creds) as s:
        _, tools = await list_all_tools(s)
        spec = [{"toolSpec": {"name": t.name, "description": (t.description or "")[:900], "inputSchema": {"json": t.inputSchema}}} for t in tools if t.name in WANT]
        sysmsg = (f"You are a data analyst agent. The Agent Context id is {AID}; the Glue connection id for ExecuteSql is {st['connection_id']}. "
                  f"Table ARN: arn:aws:glue:{REGION}:{st['account']}:table/{st['db']}/{PREFIX}_loans. Prefer AgenticRetrieve for business-term questions. Answer concisely.")
        msgs = [{"role": "user", "content": [{"text": Q}]}]; log = []; t0 = time.time()
        for _ in range(8):
            r = br.converse(modelId=MODEL, system=[{"text": sysmsg}], messages=msgs, toolConfig={"tools": spec}, inferenceConfig={"maxTokens": 1200, "temperature": 0})
            m = r["output"]["message"]; msgs.append(m)
            if r["stopReason"] != "tool_use":
                ans = "".join(b.get("text", "") for b in m["content"]); break
            res = []
            for b in m["content"]:
                if "toolUse" in b:
                    tu = b["toolUse"]; p, dt, e, raw = await call(s, tu["name"], tu["input"])
                    log.append({"tool": tu["name"], "input": tu["input"], "seconds": round(dt, 1), "is_error": e}); res.append({"toolResult": {"toolUseId": tu["toolUseId"], "content": [{"text": raw[:6000]}], "status": "error" if e else "success"}})
            msgs.append({"role": "user", "content": res})
        out = {"question": Q, "truth": gt["Q12"]["answer"], "answer": ans, "tool_calls": log, "total_seconds": round(time.time() - t0, 1)}
        print(redact(json.dumps(out, indent=1)[:2500])); save_result("t7_agent.json", out)
asyncio.run(main())
