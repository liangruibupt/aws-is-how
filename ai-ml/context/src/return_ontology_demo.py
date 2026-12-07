"""退货本体 Demo：样例图谱 + 规则判断（纯 Python，无依赖）
运行: python return_ontology_demo.py
"""
from datetime import date, timedelta

# ---------- 1. 本体三元组（实例层） ----------
T = set()
def add(s, p, o): T.add((s, p, o))

# 品类层级 & 政策
add("RunningShoes", "subCategoryOf", "Footwear")
add("Footwear", "governedBy", "Policy_Footwear_NonQuality")
add("Footwear", "governedBy", "Policy_Footwear_Quality")
POLICY = {
    "Policy_Footwear_NonQuality": dict(forQuality=False, windowDays=30, clause="Clause_3_2"),
    "Policy_Footwear_Quality":    dict(forQuality=True,  windowDays=90, clause="Clause_3_5"),
}
CLAUSE = {
    "Clause_3_2": ("鞋类非质量问题：签收后30天内，未穿着外出、吊牌鞋盒完好可退，运费由买家承担",
                   "s3://policy-kb/return-policy-v2026.pdf#sec3.2"),
    "Clause_3_5": ("鞋类质量问题：签收后90天内可退换，运费由商家承担，需上传照片",
                   "s3://policy-kb/return-policy-v2026.pdf#sec3.5"),
}
# 退货原因 + 同义词
REASON = {
    "SizeMismatch":  dict(label="尺码不符", quality=False, alt=["挤脚", "偏小", "偏大", "不合脚", "码数不对", "尺码"]),
    "QualityDefect": dict(label="质量问题", quality=True,  alt=["开胶", "断底", "破损", "脱线", "质量"]),
}
TIER = {"Gold": 15, "Silver": 7, "Normal": 0}

CUSTOMERS = {"alice@example.com": dict(id="C001", tier="Gold"),
             "bob@example.com":   dict(id="C002", tier="Normal")}
ORDERS = {
    "O88123": dict(cust="C001", sku="SKU-RUN-42", delivered=date(2026,12,1),  final=False),
    "O77001": dict(cust="C002", sku="SKU-RUN-40", delivered=date(2026,10,20), final=False),
    "O77002": dict(cust="C002", sku="SKU-RUN-CUST", delivered=date(2026,12,3), final=True),
}
PRODUCT = {"SKU-RUN-42": ("跑鞋 42码", "RunningShoes"),
           "SKU-RUN-40": ("跑鞋 40码", "RunningShoes"),
           "SKU-RUN-CUST": ("定制跑鞋", "RunningShoes")}

# ---------- 2. 图遍历 ----------
def ancestors(cat):
    out, cur = [cat], cat
    while True:
        nxt = [o for s,p,o in T if s==cur and p=="subCategoryOf"]
        if not nxt: return out
        cur = nxt[0]; out.append(cur)

def policies_for(cat):
    return [o for c in ancestors(cat) for s,p,o in T if s==c and p=="governedBy"]

def normalize_reason(text):
    for code, r in REASON.items():
        if any(k in text for k in r["alt"]): return code
    return None

# ---------- 3. 规则判断 ----------
def evaluate(user_email, order_id, utterance, condition="UNWORN", today=date(2026,12,7)):
    trace = []
    cust = CUSTOMERS.get(user_email)
    order = ORDERS.get(order_id)
    if not cust or not order or order["cust"] != cust["id"]:
        return dict(eligible=False, reason="ACL：订单不属于当前用户", trace=trace)
    code = normalize_reason(utterance)
    trace.append(f"原因归一：'{utterance}' → {code}")
    if not code: return dict(eligible=None, reason="无法识别原因，转人工", trace=trace)
    r = REASON[code]
    name, cat = PRODUCT[order["sku"]]
    trace.append(f"品类：{name} → {' ⊂ '.join(ancestors(cat))}")
    pol = next(p for p in policies_for(cat) if POLICY[p]["forQuality"] == r["quality"])
    P = POLICY[pol]
    extra = TIER[cust["tier"]] if not r["quality"] else 0
    deadline = order["delivered"] + timedelta(days=P["windowDays"] + extra)
    trace.append(f"政策：{pol}（{P['windowDays']}天）+ 会员{cust['tier']} {extra}天 → 截止 {deadline}")
    text, uri = CLAUSE[P["clause"]]
    checks = [
        ("R1 时限", today <= deadline, f"已超过退货期（截止 {deadline}）"),
        ("R2 商品状态", r["quality"] or condition == "UNWORN", "已穿着外出，不满足非质量退货条件，建议换货/转人工"),
        ("R3 排除项", r["quality"] or not order["final"], "定制/清仓商品不支持非质量退货"),
    ]
    for nm, ok, msg in checks:
        trace.append(f"{nm}：{'通过' if ok else '不通过'}")
        if not ok:
            return dict(eligible=False, reason=msg, clause=text, source=uri, trace=trace)
    return dict(eligible=True, reason=f"可退，请于 {deadline} 前提交", clause=text, source=uri, trace=trace)

# ---------- 4. 测试用例 ----------
if __name__ == "__main__":
    cases = [
        ("alice@example.com", "O88123", "上周买的跑鞋挤脚，能退吗？", "UNWORN"),
        ("alice@example.com", "O88123", "跑鞋有点偏小", "WORN"),
        ("bob@example.com",   "O77001", "鞋子码数不对想退", "UNWORN"),
        ("bob@example.com",   "O77001", "鞋底开胶了", "WORN"),
        ("bob@example.com",   "O77002", "定制款挤脚", "UNWORN"),
        ("bob@example.com",   "O88123", "我要退这个", "UNWORN"),
    ]
    for i, (u, o, q, c) in enumerate(cases, 1):
        res = evaluate(u, o, q, c)
        flag = {True: "✅ 可退", False: "❌ 不可退", None: "⚠️ 转人工"}[res["eligible"]]
        print(f"\n[{i}] {u} | {o} | “{q}” | 状态={c}")
        for t in res["trace"]: print("    ·", t)
        print(f"  → {flag}：{res['reason']}")
        if res.get("clause"): print(f"    依据：{res['clause']}\n    原文：{res['source']}")
