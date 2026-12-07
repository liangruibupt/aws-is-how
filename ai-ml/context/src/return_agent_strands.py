"""退货 Strands Agent 版
依赖: pip install strands-agents boto3   （需 Bedrock 模型访问权限 + AWS 凭证）
同目录需有 return_ontology_demo.py（提供本体数据与规则引擎）
运行: python return_agent_strands.py
"""
import os
from datetime import date
from strands import Agent, tool
from strands.models import BedrockModel
import return_ontology_demo as onto

# 模拟登录态：真实场景从 Cognito / Identity Center token 取，绝不让模型自己填身份
CURRENT_USER = os.getenv("DEMO_USER", "alice@example.com")
TODAY = date(2026, 12, 7)


@tool
def list_my_orders() -> list:
    """列出当前登录用户的订单（订单号、商品、签收日期），用于定位用户说的是哪一单。"""
    cid = onto.CUSTOMERS[CURRENT_USER]["id"]
    return [
        {"order_id": oid, "product": onto.PRODUCT[o["sku"]][0], "delivered": str(o["delivered"])}
        for oid, o in onto.ORDERS.items() if o["cust"] == cid
    ]


@tool
def check_return_eligibility(order_id: str, reason_text: str, item_condition: str) -> dict:
    """判断某订单能否退货，返回结论、判断轨迹、政策条款原文与出处。

    Args:
        order_id: 订单号，如 O88123
        reason_text: 用户描述的退货原因原话，如"挤脚""鞋底开胶"
        item_condition: UNWORN（未穿着外出、吊牌完好）或 WORN（已穿着）；用户未说明时传 UNKNOWN
    """
    if item_condition == "UNKNOWN":
        return {"need_info": "请先询问用户鞋子是否穿着外出过、吊牌鞋盒是否完好"}
    return onto.evaluate(CURRENT_USER, order_id, reason_text, item_condition, today=TODAY)


@tool
def create_return_request(order_id: str, reason_text: str) -> dict:
    """为可退订单创建退货申请。只有在 check_return_eligibility 返回 eligible=True 且用户明确确认后才能调用。"""
    res = onto.evaluate(CURRENT_USER, order_id, reason_text, "UNWORN", today=TODAY)
    if not res["eligible"]:
        return {"error": "不满足退货条件，不能创建", "reason": res["reason"]}
    return {"return_id": f"R-{order_id}-001", "status": "CREATED", "deadline_note": res["reason"]}


SYSTEM_PROMPT = """你是运动品牌的退货客服 Agent。
规则：
1. 判断能否退货必须调用 check_return_eligibility，禁止凭常识回答时限或条件。
2. 用户没说订单号时，先 list_my_orders；多单无法确定时请用户选择。
3. 不清楚商品是否穿着过时，先追问，不要假设。
4. 答复包含：结论、原因、截止日期（如有）、引用的政策条款原文。
5. 创建退货单前必须得到用户明确确认。
6. 只用中文，简洁友好。"""

agent = Agent(
    model=BedrockModel(model_id=os.getenv("MODEL_ID", "us.anthropic.claude-sonnet-4-5-20250929-v1:0"),
                       region_name=os.getenv("AWS_REGION", "us-east-1")),
    system_prompt=SYSTEM_PROMPT,
    tools=[list_my_orders, check_return_eligibility, create_return_request],
)

if __name__ == "__main__":
    print(f"当前用户：{CURRENT_USER}（输入 exit 退出）")
    while True:
        q = input("\n你：").strip()
        if q.lower() in {"exit", "quit"}:
            break
        agent(q)
