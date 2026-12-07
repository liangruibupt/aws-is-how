"""退货 Strands Agent —— 条款原文改为从真实 Bedrock Knowledge Base 检索
依赖: pip install strands-agents boto3 mcp
同目录需有 return_ontology_demo.py（规则引擎 + 样例订单）

两种 KB 接入方式（KB_MODE 环境变量切换）:
  retrieve : 直接调 bedrock-agent-runtime Retrieve API（默认，最简单）
  gateway  : 通过 AgentCore Gateway 的 Managed KB connector，以 MCP 工具暴露给 Agent

环境变量:
  KB_ID            Knowledge Base ID（retrieve 模式必填）
  AWS_REGION       默认 us-east-1
  MODEL_ID         Bedrock 模型或推理配置 ID
  KB_MODE          retrieve | gateway
  GATEWAY_URL      gateway 模式必填，如 https://xxx.gateway.bedrock-agentcore.us-east-1.amazonaws.com/mcp
  GATEWAY_TOKEN    gateway 模式的 Bearer token（Cognito/IdP 签发）
  DEMO_USER        模拟登录用户，默认 alice@example.com
  POLICY_VERSION   政策版本 metadata，默认 2026

KB 文档要求：每个条款一个文件，并配同名 <file>.metadata.json，例如
  {"metadataAttributes": {"clause_id": "3.2", "category": "footwear",
                          "issue_type": "non_quality", "policy_version": "2026"}}
"""
import os
from datetime import date

import boto3
from strands import Agent, tool
from strands.models import BedrockModel
import return_ontology_demo as onto

REGION = os.getenv("AWS_REGION", "us-east-1")
KB_ID = os.getenv("KB_ID", "")
KB_MODE = os.getenv("KB_MODE", "retrieve")
CURRENT_USER = os.getenv("DEMO_USER", "alice@example.com")
TODAY = date(2026, 12, 7)
MIN_SCORE = float(os.getenv("KB_MIN_SCORE", "0.4"))

# 规则引擎的条款 ID → KB 文档 metadata（每个条款一个文档 + 同名 .metadata.json）
CLAUSE_META = {
    "Clause_3_2": {"clause_id": "3.2", "category": "footwear", "issue_type": "non_quality"},
    "Clause_3_5": {"clause_id": "3.5", "category": "footwear", "issue_type": "quality"},
}
CLAUSE_QUERY = {
    "Clause_3_2": "鞋类 非质量问题 退货 时限 条件",
    "Clause_3_5": "鞋类 质量问题 退换货 时限 运费",
}
POLICY_VERSION = os.getenv("POLICY_VERSION", "2026")

kb_rt = boto3.client("bedrock-agent-runtime", region_name=REGION)


def build_filter(meta: dict) -> dict:
    """把 {k: v} 转成 Bedrock KB 的 andAll/equals filter。"""
    conds = [{"equals": {"key": k, "value": v}} for k, v in meta.items()]
    return conds[0] if len(conds) == 1 else {"andAll": conds}


def kb_retrieve(query: str, k: int = 3, flt: dict | None = None) -> list:
    """调用 Bedrock KB Retrieve，返回 [{text, score, source, metadata}]。"""
    if not KB_ID:
        raise RuntimeError("未设置 KB_ID")
    vcfg = {"numberOfResults": k}
    if flt:
        vcfg["filter"] = flt
    resp = kb_rt.retrieve(
        knowledgeBaseId=KB_ID,
        retrievalQuery={"text": query},
        retrievalConfiguration={"vectorSearchConfiguration": vcfg},
    )
    out = []
    for r in resp.get("retrievalResults", []):
        loc = r.get("location", {})
        src = (loc.get("s3Location", {}).get("uri")
               or loc.get("webLocation", {}).get("url")
               or loc.get("confluenceLocation", {}).get("url")
               or loc.get("sharePointLocation", {}).get("url")
               or str(loc.get("type", "")))
        out.append({"text": r["content"]["text"], "score": round(r.get("score", 0), 3),
                    "source": src, "metadata": r.get("metadata", {})})
    return out


def fetch_clause(clause_id: str) -> dict:
    """按 metadata 精确取条款原文（clause_id + policy_version）。
    filter 命中为空时如实返回，不降级为无过滤的语义召回，避免拿错条款。"""
    meta = {**CLAUSE_META[clause_id], "policy_version": POLICY_VERSION}
    try:
        hits = kb_retrieve(CLAUSE_QUERY[clause_id], k=3, flt=build_filter(meta))
    except Exception as e:  # noqa: BLE001
        return {"clause_status": f"KB 检索失败：{e}"}
    if not hits:
        return {"clause_status": f"KB 中未找到 clause_id={meta['clause_id']}、版本 {POLICY_VERSION} 的条款，需人工核实",
                "filter": meta}
    # 同一条款可能被切成多块：按得分拼接（同源文档）
    text = "\n".join(h["text"] for h in hits)[:1200]
    return {"clause_status": "ok", "clause": text, "source": hits[0]["source"],
            "clause_id": meta["clause_id"], "policy_version": POLICY_VERSION}


@tool
def list_my_orders() -> list:
    """列出当前登录用户的订单（订单号、商品、签收日期），用于定位用户说的是哪一单。"""
    cid = onto.CUSTOMERS[CURRENT_USER]["id"]
    return [{"order_id": oid, "product": onto.PRODUCT[o["sku"]][0], "delivered": str(o["delivered"])}
            for oid, o in onto.ORDERS.items() if o["cust"] == cid]


@tool
def check_return_eligibility(order_id: str, reason_text: str, item_condition: str) -> dict:
    """判断某订单能否退货，返回结论、判断轨迹，以及从知识库检索到的政策条款原文与出处。

    Args:
        order_id: 订单号，如 O88123
        reason_text: 用户描述的退货原因原话，如"挤脚""鞋底开胶"
        item_condition: UNWORN（未穿着外出、吊牌完好）/ WORN（已穿着）/ UNKNOWN（用户未说明）
    """
    if item_condition == "UNKNOWN":
        return {"need_info": "请先询问用户鞋子是否穿着外出过、吊牌鞋盒是否完好"}
    res = onto.evaluate(CURRENT_USER, order_id, reason_text, item_condition, today=TODAY)
    # 用 KB 原文替换 Demo 里写死的条款
    code = onto.normalize_reason(reason_text)
    if code and "clause" in res:
        is_q = onto.REASON[code]["quality"]
        clause_id = next(p["clause"] for p in onto.POLICY.values() if p["forQuality"] == is_q)
        res.pop("clause", None); res.pop("source", None)
        res.update(fetch_clause(clause_id))
    return res


@tool
def search_policy(question: str, category: str = "") -> list:
    """按用户问题检索退换货政策、尺码指南、FAQ 原文（用于回答规则以外的一般性政策问题）。

    Args:
        question: 用户问题
        category: 可选品类过滤，如 footwear / apparel；不确定时留空
    """
    meta = {"policy_version": POLICY_VERSION}
    if category:
        meta["category"] = category
    return [h for h in kb_retrieve(question, k=4, flt=build_filter(meta)) if h["score"] >= MIN_SCORE]


@tool
def create_return_request(order_id: str, reason_text: str) -> dict:
    """为可退订单创建退货申请。只有 check_return_eligibility 返回 eligible=True 且用户明确确认后才能调用。"""
    res = onto.evaluate(CURRENT_USER, order_id, reason_text, "UNWORN", today=TODAY)
    if not res["eligible"]:
        return {"error": "不满足退货条件，不能创建", "reason": res["reason"]}
    return {"return_id": f"R-{order_id}-001", "status": "CREATED", "deadline_note": res["reason"]}


SYSTEM_PROMPT = """你是运动品牌的退货客服 Agent。
1. 判断能否退货必须调用 check_return_eligibility，禁止凭常识回答时限或条件。
2. 用户没说订单号时先 list_my_orders；多单无法确定时请用户选择。
3. 不清楚商品是否穿着过时先追问。
4. 答复包含：结论、原因、截止日期（如有）、政策条款原文摘录及出处（source）。
   若 clause_status 不是 ok，要告知用户条款需人工核实，不得编造条款。
5. 一般政策咨询（不涉及具体订单）用知识库检索工具回答，并给出出处。
6. 创建退货单前必须得到用户明确确认。只用中文，简洁友好。"""

model = BedrockModel(model_id=os.getenv("MODEL_ID", "us.anthropic.claude-sonnet-4-5-20250929-v1:0"),
                     region_name=REGION)
base_tools = [list_my_orders, check_return_eligibility, create_return_request]


def run_repl(agent):
    print(f"当前用户：{CURRENT_USER} | KB_MODE={KB_MODE}（输入 exit 退出）")
    while True:
        q = input("\n你：").strip()
        if q.lower() in {"exit", "quit"}:
            break
        agent(q)


if __name__ == "__main__":
    if KB_MODE == "gateway":
        # 一般政策检索改走 AgentCore Gateway 上的 Managed KB connector（MCP 工具）
        from mcp.client.streamable_http import streamablehttp_client
        from strands.tools.mcp import MCPClient

        url, token = os.environ["GATEWAY_URL"], os.environ["GATEWAY_TOKEN"]
        gw = MCPClient(lambda: streamablehttp_client(url, headers={"Authorization": f"Bearer {token}"}))
        with gw:
            gw_tools = gw.list_tools_sync()
            print("Gateway 工具：", [t.tool_name for t in gw_tools])
            run_repl(Agent(model=model, system_prompt=SYSTEM_PROMPT, tools=base_tools + gw_tools))
    else:
        run_repl(Agent(model=model, system_prompt=SYSTEM_PROMPT, tools=base_tools + [search_policy]))
