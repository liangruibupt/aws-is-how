"""02_mcp_client.py - T2: SigV4 MCP client against https://context-mcp.us-east-1.api.aws/mcp.

Lists tools (pagination), then calls SearchAgentContext, TraverseAgentContext, ExecuteSql, AgenticRetrieve, AgenticRetrieveStream
and records latency / response shape / citations to results/t2_*.json.  Run: python 02_mcp_client.py
"""
import asyncio, json, sys
from common import *
from mcp_sigv4 import open_session, list_all_tools, call

st = load_state(); AID = st["agent_context_id"]; CONN = st["connection_id"]; ACC = st["account"]
out = {"endpoint": f"https://context-mcp.{REGION}.api.aws/mcp", "calls": []}


def rec(name, args, parsed, dt, err, raw):
    out["calls"].append({"tool": name, "args": args, "seconds": round(dt, 2), "is_error": err, "response": parsed if len(raw) < 60000 else raw[:60000] + "...(truncated)"})
    print(f"{name}: {dt:.1f}s error={err} bytes={len(raw)}")


async def main():
    creds = session().get_credentials().get_frozen_credentials()
    async with open_session(creds) as s:
        pages, tools = await list_all_tools(s)
        out["tools_pages"] = pages; out["tool_count"] = len(tools)
        out["tool_schemas"] = {t.name: {"description": t.description, "inputSchema": t.inputSchema} for t in tools}
        # 1) search - collect all nodes
        nodes = []; tok = None
        for _ in range(15):
            a = {"agentContextId": AID, "query": "loans customers columns", "searchType": "AUTO", "maxResults": 50}
            if tok: a["nextToken"] = tok
            p, dt, e, raw = await call(s, "context___SearchAgentContext", a)
            if _ == 0: rec("context___SearchAgentContext", a, p, dt, e, raw)
            if e or not isinstance(p, dict): break
            nodes += p.get("items", []); tok = p.get("nextToken")
            if not tok: break
        out["search_node_count"] = len(nodes)
        out["search_nodes"] = [{"nodeId": n.get("nodeId"), "entityType": n.get("entityType"), "summary": (n.get("summary") or "")[:200]} for n in nodes]
        types = {}
        for n in nodes:
            k = (n.get("nodeId") or "").split(":")[0]; types[k] = types.get(k, 0) + 1
        out["search_node_types"] = types
        # 2) traverse from loans table
        loans = [n for n in nodes if (n.get("nodeId") or "").startswith("glueTable:") and "ctxtest_loans%2Fctxtest_loans" in n["nodeId"]]
        if loans:
            a = {"agentContextId": AID, "nodeId": loans[0]["nodeId"], "traversalStrategy": {"direction": "BOTH", "maxDepth": 2}, "maxResults": 100}
            p, dt, e, raw = await call(s, "context___TraverseAgentContext", a); rec("context___TraverseAgentContext", a, p, dt, e, raw)
        # 3) ExecuteSql
        tarn = f"arn:aws:glue:{REGION}:{ACC}:table/{st['db']}/{PREFIX}_loans"
        a = {"agentContextId": AID, "connectionId": CONN, "query": {"sql": {"statement": f'SELECT "segment", COUNT(*) AS "n", SUM("amount") AS "amt" FROM "{tarn}" GROUP BY "segment" ORDER BY "segment"', "tables": [{"glueTableArn": tarn}]}}}
        p, dt, e, raw = await call(s, "context___ExecuteSql", a); rec("context___ExecuteSql", a, p, dt, e, raw)
        # 4) AgenticRetrieve (rule question)
        a = {"agentContextId": AID, "messages": [{"role": "USER", "content": "What is the average default risk of the loan portfolio in region NA?"}]}
        p, dt, e, raw = await call(s, "context___AgenticRetrieve", a); rec("context___AgenticRetrieve", a, p, dt, e, raw)
        # 5) AgenticRetrieveStream
        a = {"agentContextId": AID, "messages": [{"role": "USER", "content": "Which table holds the loans and what columns does it have?"}]}
        p, dt, e, raw = await call(s, "context___AgenticRetrieveStream", a); rec("context___AgenticRetrieveStream", a, p, dt, e, raw)

asyncio.run(main())
save_result("t2_mcp.json", out)
print("tools:", out["tool_count"], [len(p) for p in out["tools_pages"]], "nodes:", out.get("search_node_count"), out.get("search_node_types"))
