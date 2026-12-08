# AWS Context 与 Knowledge base 和 Ontology 的差异和集成问题

## 背景问题：
跑鞋尺码不合适/挤脚，非质量问题，是否可以退款？退款条件和时限是什么？这个是应该走知识库还是走AWS Context ？ 还是说有了AWS Context 之后，统一的上下文，本体，知识库都可以走AWS Context 一个服务了？

简短回答：**这两个服务不是替代关系，而是上下叠在一起用。** Knowledge Base 负责存放和检索文档；AWS Context 在它上面建一层统一的业务语义和规则图谱，并做权限治理。你举的"跑鞋挤脚能不能退"这个问题，最好两者一起用。

## 一、AWS Context 与 Knowledge base 两者的定位

| 维度 | Bedrock Managed Knowledge Base | AWS Context |
|---|---|---|
| 本质 | 文档检索（RAG）：切块、向量化、检索原文片段 | 治理后的业务上下文图谱（Agent Context），包含数据、业务定义和规则 |
| 数据源 | 文档类：S3、SharePoint、Confluence 等 | 范围更广：Glue Data Catalog、三方目录和数据库、三方应用、非结构化文档，**也能接 Managed KB** |
| 本体 | 没有 | 有，按本体抽取实体和关系 |
| 擅长回答 | "政策原文怎么写" | "这个用户、这笔订单、这个商品适用哪条规则" |
| 对 Agent 的接口 | Retrieve API，或作为 AgentCore Gateway 的 MCP connector | MCP 工具和 API |

**集成方式**：在 AWS Context 里创建一个类型为 `BEDROCK_KNOWLEDGE_BASE` 的 connection，再把它绑定到 Agent Context。之后 KB 每同步一次，就把内容推给 AWS Context 做本体抽取，同时把每篇文档的 ACL 复制到抽出的节点上。查询时，AWS Context 会回读 KB，返回原文，并核实当前用户还有没有权限读。

要注意几点：
- KB 和 Agent Context 必须在**同一个 Region**。跨账号可以，但要配置资源策略。
- AWS Context **不会自己调度同步**，同步节奏由 KB 的 sync 设置决定。
- 如果数据源没开 ACL 爬取，文档会被当成公开内容。

## 追问：AWS Context是不是就是托管的 ontology？

**本体是 AWS Context 的核心**，但它托管的不只是本体，而是"本体 + 按本体组织起来的数据图谱 + 业务规则 + 权限治理 + 给 Agent 用的查询接口"这一整套。

### AWS Context 管了哪些东西

| 层 | 内容 | 只托管本体的话有没有 |
|---|---|---|
| **本体（Schema）** | 业务实体类型和关系，比如订单、商品、退货政策 | 有 |
| **实例图谱** | 从 Glue Data Catalog、三方数据库和应用、Managed KB、文档等接入数据，按本体抽取实体和关系，生成具体节点 | 没有 |
| **业务定义和规则** | Agent Context 是一个"治理过的图"，里面包含数据、业务定义和规则 | 没有 |
| **权限治理** | 把文档的 ACL 复制到节点上，查询时按用户身份再校验一次 | 没有 |
| **Agent 接口** | 通过 MCP 工具和 API 访问 | 没有 |

所以更准确的说法是：**AWS Context 是一个托管的、以本体为骨架的 Agent 上下文层（Agent Context）**。

### 接数据源的两条路径

文档里写了两种把数据接进图谱的方式：
- **结构化数据源**：先按源系统的 schema 生成节点，再把这些节点链接到共享的本体类型上。
- **非结构化内容**：按本体做抽取，识别出业务实体和关系，加进图谱。

不管走哪条，本体都是用来对齐语义的中心，图谱里的内容都挂在本体下面。

### 和 Context Ontology Accelerator（COA）的关系

- **COA**：开源（Apache 2.0），需要自己部署。它用 Neptune 存图、OpenSearch Serverless 做向量检索、Bedrock 跑模型，审核过的本体以 W3C 标准格式存在你自己的图谱里，通过 MCP 提供给 Agent。
- **AWS Context**：推测它是 COA 这套能力的托管版，帮你省掉自己搭建和运维的工作。依据是已知资料里这么描述过它，但把握不高，没有找到官方原话把两者直接对应起来。也没有核实它是否支持导入自定义的 OWL 本体，需要以正式文档为准。

### 对选型的影响

- **只需要统一业务术语，Agent 不做规则判断**：用 COA 自建本体，或者先用 KB 加 metadata，都比较轻。
- **要跨系统关联数据、按规则下结论、按用户控制权限**（比如前面的退货场景）：这正是 AWS Context 适合的场景。

## 二、"跑鞋挤脚能不能退"该走哪条路

这个问题其实分两层：

1. **政策原文**："非质量问题，30 天内、未穿着、吊牌完好可以退"。这类信息放在退换货政策文档里，**由 KB 承载**，用来给出可以引用的原文。
2. **对具体订单下结论**：要判断这个用户、这笔订单能不能退，得知道几件事：
   - 跑鞋属不属于"鞋类、可试穿"这个品类，"挤脚"算不算"尺码不符、非质量问题"；
   - 下单或签收日期离今天多少天，有没有超过时限；
   - 会员等级有没有更长的退货期，是不是促销或定制款等不可退商品。

   这些需要把订单库、商品主数据、会员系统和政策规则**关联起来**，正是 **AWS Context 的本体加规则图谱**擅长的。

**推荐架构**：Agent 通过 MCP 调 AWS Context，AWS Context 里绑定两类来源：一是政策 KB，二是订单、商品、会员数据（经 Glue Catalog 或数据库接入）。这样一次调用就能拿到"结论 + 依据的政策原文 + 订单事实"。

只做 FAQ 式问答（"你们退货政策是什么"）的话，**只用 KB 就够了**，更简单也更便宜。

## 三、有了 AWS Context，是不是只用它一个服务就行？

**从 Agent 的视角看，基本是的。** Agent 只需要对接 AWS Context 这一个统一入口，上下文、本体和权限都由它来管。

**从架构上看，不是的**，KB 仍然存在，原因有三：
- 至少在 Managed KB 这条路径上，文档的解析、切块和同步还是 KB 在做。AWS Context 从 KB 接收内容，查询时也回读 KB 拿原文。我没有核实 AWS Context 直接接入文档源时的具体行为。
- KB 仍然是可以独立使用的 RAG 服务，适合不需要本体和规则推理的简单场景。
- 已经在用的 KB 不需要迁移，直接挂进 Agent Context 就行。

一句话总结：**KB 负责"找到原文"，AWS Context 负责"理解业务、按规则和权限给出答案"。** 简单问答用 KB，涉及跨系统关联和规则判断的 Agent 场景，用 AWS Context 统一入口，下面接 KB。

## 四、退货 Agent 参考架构
这张参考架构图对应退货问答场景，主线是 AWS Context 统一入口，下面挂接 KB 和业务数据：

**Agent 只对接 AWS Context，一次调用拿到"结论 + 政策原文 + 订单事实"**

![退货 Agent 参考架构：渠道（用户 / 客服、身份）、Agent 层（退货 Agent、AgentCore Gateway、Guardrails · Memory）、上下文层（AWS Context）、数据源（Bedrock Managed KB、订单 / 物流数据、商品 & 会员主数据、OMS / 退款系统）](media/return-agent-reference-architecture.svg)

紫色＝问答实时路径；灰色＝数据同步 / 治理 / 执行路径。

- **① 提问 → 判断**：Agent 带上用户身份，通过 MCP 调 AWS Context。Context 结合本体规则和订单事实，判断"挤脚＝尺码不符·非质量"，再校验时限、商品状态和会员权益。
- **② 依据可追溯**：KB 每次同步时把内容推给 Context；查询时 Context 回读 KB 原文，并再次校验 ACL。答复里附上政策条款引用。
- **③ 执行**：用户确认后，Agent 通过 Gateway 调用 OMS 创建退货单。高风险动作建议加人工审批。
- **简化版**：只做政策 FAQ 时，可以去掉 Context，Agent 通过 Gateway 的 KB connector 直接走 RAG。

图里的产品状态和约束：
- KB 和 AWS Context 必须**在同一个 Region**。
- KB 的同步节奏决定 AWS Context 里内容的新鲜度，AWS Context 自己不调度同步。
- **AWS Context 目前可能还是 Preview 或 coming soon 状态**，给客户落地前要先确认它的可用状态和 Region 覆盖。

## 五、退货场景的本体样例

它是示意性设计，不是 AWS Context 的官方 schema 格式。Context Ontology Accelerator 把本体存成 W3C 开放标准（OWL/RDF），所以样例也用 Turtle 来写，可以直接拿去改。

### 5.1 核心实体（Classes）

| 实体 | 关键属性 | 来源系统 |
|---|---|---|
| **Customer** 用户 | customerId, email（用于 ACL 匹配）, memberTier | 会员系统 |
| **MemberTier** 会员等级 | tierName, extraReturnDays | 会员系统 |
| **Order** 订单 | orderId, orderDate, channel, status | 订单库 |
| **OrderLine** 订单行 | qty, paidAmount, isPromo | 订单库 |
| **Shipment** 物流 | deliveredDate | 物流系统 |
| **Product** 商品（SKU） | sku, size, isCustomized, isFinalSale | 商品主数据 |
| **Category** 品类 | name, parentCategory（如 跑鞋 ⊂ 鞋类） | 商品主数据 |
| **ReturnReason** 退货原因 | code, isQualityIssue | 原因字典 |
| **ReturnPolicy** 退货政策 | windowDays, conditions, effectiveFrom/To | **KB 政策文档抽取** |
| **PolicyClause** 政策条款 | clauseText, docUri（回指 KB 原文） | **KB** |
| **ReturnRequest** 退货申请 | requestDate, itemCondition, decision | OMS |

### 5.2 关系（Object Properties）

```
Customer   ──placed──────────▶ Order
Customer   ──hasTier─────────▶ MemberTier
Order      ──hasLine─────────▶ OrderLine ──ofProduct──▶ Product ──inCategory──▶ Category
Order      ──fulfilledBy─────▶ Shipment
Category   ──governedBy──────▶ ReturnPolicy ──hasClause──▶ PolicyClause
ReturnRequest ──forLine──────▶ OrderLine
ReturnRequest ──hasReason────▶ ReturnReason
ReturnRequest ──evaluatedBy──▶ ReturnPolicy
```

**同义词映射**，这一步是本体的关键价值：
"挤脚 / 偏小 / 偏大 / 不合脚 / 码数不对" 统一映射到 `ReturnReason:SizeMismatch`（`isQualityIssue = false`）。
"开胶 / 断底 / 破损" 统一映射到 `ReturnReason:QualityDefect`（`isQualityIssue = true`）。

### 5.3 退货本体关系图

**"挤脚能退吗"沿紫色路径走到条款原文：原因 → 订单行 → 品类 → 政策 → 条款**

![退货本体关系图：Customer、MemberTier、Order、Shipment、OrderLine、Product、Category（跑鞋 / 鞋类）、ReturnRequest、ReturnReason、ReturnPolicy、PolicyClause 之间的关系，紫色为一次问答的遍历路径](media/return-ontology-graph.svg)

11 类实体。图例：紫色实线＝问答遍历路径；灰色实线＝其他关系；紫色虚线框＝来自 KB 文档抽取的实体。

1. **归一原因**：ReturnRequest 里的"挤脚"沿 hasReason 匹配到 SizeMismatch（isQualityIssue=false）。
2. **定位订单行**：先按用户身份校验 Customer → placed → Order#88123 → hasLine → Line#1，ReturnRequest 再通过 forLine 指向这一行。
3. **找政策**：ofProduct → 跑鞋 → subCategoryOf* → 鞋类 → governedBy → 非质量政策（30 天）。
4. **叠加权益与时限**：Gold 会员 +15 天；Order 通过 fulfilledBy 查到 12/1 签收，截止 1/15，今天 12/7，在时限内。
5. **回溯条款**：hasClause → §3.2 → docUri 回读 KB 原文并校验 ACL；ReturnRequest 通过 evaluatedBy 记录这次判断用的是哪条政策。结论：可退（需未穿着外出）。

### 5.4 Turtle 样例

```turtle
@prefix rt:   <https://example.com/retail/ontology#> .
@prefix owl:  <http://www.w3.org/2002/07/owl#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .

### Classes
rt:Customer a owl:Class .    rt:Order a owl:Class .      rt:OrderLine a owl:Class .
rt:Product a owl:Class .     rt:Category a owl:Class .   rt:Shipment a owl:Class .
rt:ReturnReason a owl:Class . rt:ReturnPolicy a owl:Class . rt:PolicyClause a owl:Class .
rt:MemberTier a owl:Class .  rt:ReturnRequest a owl:Class .

### Relations
rt:placed      a owl:ObjectProperty ; rdfs:domain rt:Customer ; rdfs:range rt:Order .
rt:hasLine     a owl:ObjectProperty ; rdfs:domain rt:Order    ; rdfs:range rt:OrderLine .
rt:ofProduct   a owl:ObjectProperty ; rdfs:domain rt:OrderLine; rdfs:range rt:Product .
rt:inCategory  a owl:ObjectProperty ; rdfs:domain rt:Product  ; rdfs:range rt:Category .
rt:subCategoryOf a owl:TransitiveProperty .
rt:governedBy  a owl:ObjectProperty ; rdfs:domain rt:Category ; rdfs:range rt:ReturnPolicy .
rt:hasClause   a owl:ObjectProperty ; rdfs:range rt:PolicyClause .
rt:hasTier     a owl:ObjectProperty ; rdfs:range rt:MemberTier .

### Attributes
rt:windowDays      a owl:DatatypeProperty ; rdfs:range xsd:integer .
rt:extraReturnDays a owl:DatatypeProperty ; rdfs:range xsd:integer .
rt:isQualityIssue  a owl:DatatypeProperty ; rdfs:range xsd:boolean .
rt:isFinalSale     a owl:DatatypeProperty ; rdfs:range xsd:boolean .
rt:docUri          a owl:DatatypeProperty ; rdfs:range xsd:anyURI .

### Reference data
rt:RunningShoes rt:subCategoryOf rt:Footwear .
rt:SizeMismatch a rt:ReturnReason ;
    skos:prefLabel "尺码不符"@zh ;
    skos:altLabel "挤脚"@zh, "偏小"@zh, "偏大"@zh, "不合脚"@zh ;
    rt:isQualityIssue false .

rt:Policy_Footwear_NonQuality a rt:ReturnPolicy ;
    rt:windowDays 30 ;
    rt:hasClause rt:Clause_3_2 .
rt:Footwear rt:governedBy rt:Policy_Footwear_NonQuality .

rt:Clause_3_2 a rt:PolicyClause ;
    rdfs:comment "鞋类非质量问题：签收后30天内，未穿着外出、吊牌鞋盒完好可退" ;
    rt:docUri "s3://policy-kb/return-policy-v2026.pdf#sec3.2"^^xsd:anyURI .

rt:Gold a rt:MemberTier ; rt:extraReturnDays 15 .
```

### 5.5 业务规则（以 SHACL/SPARQL 表达判断逻辑）

```sparql
# 规则 R1：非质量问题退货是否在时限内且满足条件
PREFIX rt: <https://example.com/retail/ontology#>
SELECT ?line ?eligible ?deadline ?clauseText ?docUri WHERE {
  ?req rt:forLine ?line ; rt:hasReason ?reason ; rt:requestDate ?reqDate ;
       rt:itemCondition ?cond .
  ?reason rt:isQualityIssue false .
  ?order rt:hasLine ?line ; rt:fulfilledBy/rt:deliveredDate ?delivered .
  ?cust rt:placed ?order .
  OPTIONAL { ?cust rt:hasTier/rt:extraReturnDays ?extra }
  ?line rt:ofProduct ?p . ?p rt:inCategory/rt:subCategoryOf* ?cat ; rt:isFinalSale ?final .
  ?cat rt:governedBy ?pol . ?pol rt:windowDays ?w ; rt:hasClause ?c .
  ?c rdfs:comment ?clauseText ; rt:docUri ?docUri .
  BIND(?w + COALESCE(?extra, 0) AS ?days)
  BIND(?delivered + ?days AS ?deadline)          # 简化写法，实际用日期函数
  BIND(?reqDate <= ?deadline && ?cond = "UNWORN" && !?final AS ?eligible)
}
```

| 规则 | 判断 | 不满足时的答复 |
|---|---|---|
| R1 时限 | 签收日 + windowDays + 会员额外天数 ≥ 申请日 | "已超过 X 天退货期" |
| R2 商品状态 | itemCondition = 未穿着 / 吊牌完好 | 建议换货或转人工 |
| R3 排除项 | isFinalSale / isCustomized = false | "定制或清仓商品不支持非质量退货" |
| R4 原因分流 | isQualityIssue = true 时走质量政策（通常时限更长、运费由商家承担） | 引导上传照片 |

### 5.6 一次问答怎样在图上走一遍

> 用户："上周买的跑鞋挤脚，能退吗？"

1. **意图和实体**：从"挤脚"经 altLabel 匹配到 `SizeMismatch`（非质量）；"上周买的跑鞋"结合用户身份，定位到 `Order#88123 / Line#1 / SKU 跑鞋-42码`。
2. **图遍历**：跑鞋 ⊂ 鞋类，`governedBy` 指向 `Policy_Footwear_NonQuality`（30 天）；用户是 Gold 会员，再加 15 天。
3. **规则判断**：12/1 签收，截止日是 1/15，今天 12/7，在时限内；不是清仓款，结论**可退，前提是未穿着外出**。
4. **依据回溯**：经 `Clause_3_2.docUri` 回读 KB 原文，同时校验 ACL，答复里附上条款引用。
5. **执行**：用户确认后，Agent 通过 Gateway 创建 `ReturnRequest`。

### 5.7 落地建议

- **先小后大**：第一期只建 6 个核心类（Customer、Order、OrderLine、Product、Category、ReturnPolicy）加同义词表，跑通退货 FAQ 和资格判断，再扩展物流、会员和促销。
- **政策要版本化**：给 `ReturnPolicy` 加 `effectiveFrom/To`，按下单日期匹配当时生效的政策，避免用新政策去判断旧订单。
- **本体来源**：可以用 Context Ontology Accelerator，从数据目录和政策文档自动生成本体草稿，再由人工审核（HITL）。这比纯手工建模快得多。
- **有待核实**：AWS Context 怎样导入自定义本体（直接导入 OWL，还是走 COA 生成），以及规则用什么语法表达，以上都要以 Preview 阶段的正式文档为准。上面的 SPARQL 只用来表达逻辑。

## 六、一个可运行的 Demo

### 6.1 可运行的 Demo：[return_ontology_demo.py](src/return_ontology_demo.py)

它是纯 Python，不依赖任何库，用 `python return_ontology_demo.py` 就能跑。我已经跑过一遍，6 个用例都给出了预期结论。

这个 Demo 在本地模拟 AWS Context 的判断逻辑：用 Python 字典和三元组代替图谱，用字符串匹配代替模型做"挤脚"这类说法的归一，原文链接是假的 S3 地址。它不是真实的 AWS Context 或 Bedrock KB API 调用。

#### 代码结构
1. **本体实例**：品类层级（跑鞋 ⊂ 鞋类）、非质量政策（30 天）和质量政策（90 天）、条款原文和 docUri、退货原因的同义词、会员等级、订单和商品。
2. **图遍历**：沿 `subCategoryOf*` 向上找父品类，再沿 `governedBy` 找到对应的政策。
3. **规则判断**：先做 ACL 校验（订单是否属于当前用户），再依次检查 R1 时限、R2 商品状态、R3 排除项。质量问题走另一条政策。
4. **输出**：每个用例给出判断过程、结论和依据的条款原文。

#### 运行结果

| # | 场景 | 结论 | 命中规则 |
|---|---|---|---|
| 1 | Gold 会员，跑鞋挤脚，未穿 | ✅ 可退（2027-01-15 前） | 30 天加会员 15 天 |
| 2 | 同上，但已穿着外出 | ❌ 不可退，建议换货 | R2 商品状态 |
| 3 | 普通会员，码数不对，10/20 签收 | ❌ 已超期（11/19 截止） | R1 时限 |
| 4 | 鞋底开胶（质量问题），已穿 | ✅ 可退（90 天，商家承担运费） | 走质量政策 |
| 5 | 定制款挤脚 | ❌ 不可退 | R3 排除项 |
| 6 | 查询别人的订单 | ❌ 拒绝 | ACL |

### 6.2 Strands Agent 版：[return_agent_strands.py](src/return_agent_strands.py)

目前**只检查过 Python 语法，还没有真正运行过**。这个环境装不了 `strands-agents`，也调不了 Bedrock，所以还需要你在本地跑一遍。

#### 设计要点
- **模型只负责理解和表达，判断交给规则**：模型负责识别意图、定位订单、追问缺失的信息，最后组织成答复。能不能退，统一由 `check_return_eligibility` 根据本体规则判断。系统提示里明确禁止模型凭常识回答时限或条件。
- **身份不让模型填**：`CURRENT_USER` 来自登录态，工具里不提供传身份的参数，避免模型冒用别人的身份查订单。
- **三个工具**：

| 工具 | 作用 |
|---|---|
| `list_my_orders` | 用户没给订单号时，列出他名下的订单 |
| `check_return_eligibility` | 判断能否退货。不知道鞋子穿没穿过时，会返回 `need_info`，让模型先去追问 |
| `create_return_request` | 创建退货单。只有判断为可退、且用户明确确认后才能调用，工具内部还会再校验一次 |

#### 本地运行
```bash
pip install strands-agents boto3
# 把 return_ontology_demo.py 和本文件放在同一目录
export AWS_REGION=us-east-1
export MODEL_ID=us.anthropic.claude-sonnet-4-5-20250929-v1:0   # 换成你账号已开通的模型或推理配置
python return_agent_strands.py
# 换用户测越权：DEMO_USER=bob@example.com python return_agent_strands.py
```

**建议测试的对话**："上周买的跑鞋挤脚，能退吗？"
预期流程：Agent 先列出订单，然后追问鞋子穿没穿过；你回答"没穿过"后，它会给出可退的结论（2027-01-15 前），并引用 §3.2 条款；你确认后，它再创建退货单。

#### 接到生产环境要替换什么
- 规则引擎和数据：换成 AWS Context 的 MCP 工具（目前还是 Preview），或者 Neptune。
- 条款原文：换成通过 AgentCore Gateway 接入的 Managed KB。
- 部署：CURRENT_USER 改为从 Cognito 或 Identity Center 的 token 解析，整个 Agent 部署到 AgentCore Runtime。


### 6.3 条款原文现在改成从真实的 Bedrock KB 检索了。文件已经写好，**目前只检查过语法，还没有接真实的 KB 和 Gateway 跑过**，这个环境没有你的 AWS 凭证。

- 代码：[return_agent_strands_kb.py](src/return_agent_strands_kb.py)
- 样例政策文档：[return-policy-v2026.md](src/return-policy-v2026.md)。可以直接上传到 KB 的 S3 数据源里测试，内容和规则引擎里的 30 天、90 天、会员加天数一致。

#### 改了什么
- **规则引擎决定用哪条政策，KB 提供条款原文**：`check_return_eligibility` 先用本体规则判断出该用 §3.2 还是 §3.5，再调 `Retrieve` 取回原文，返回 `clause`、`source` 和 `score`。
- **不编造条款**：检索失败或相关度低于阈值（`KB_MIN_SCORE`，默认 0.4）时，返回 `clause_status` 并说明原因，系统提示要求 Agent 告诉用户需要人工核实。Demo 里写死的条款文本已经去掉了，不会再用它兜底。
- **新增一般政策咨询**：比如"尺码怎么选"这类和订单无关的问题，Agent 会直接检索 KB 回答，并给出出处。
- **两种接入方式**，用 `KB_MODE` 切换：

| 模式 | 方式 | 适用 |
|---|---|---|
| `retrieve`（默认） | 直接调 `bedrock-agent-runtime.retrieve` | 本地验证，最简单 |
| `gateway` | 用 Strands 的 MCPClient 连 AgentCore Gateway 上的 Managed KB connector | 生产环境，统一做鉴权和治理 |

#### 运行步骤
```bash
pip install strands-agents boto3 mcp
# 1) 把 return-policy-v2026.md 上传到 KB 的 S3 数据源，并 Sync
# 2) 本地验证
export AWS_REGION=us-east-1 KB_ID=<你的KB ID>
python return_agent_strands_kb.py
# 3) 走 Gateway
export KB_MODE=gateway GATEWAY_URL=<gateway mcp url> GATEWAY_TOKEN=<bearer token>
python return_agent_strands_kb.py
```
需要的 IAM 权限：`bedrock:Retrieve`、`bedrock:InvokeModel`（Converse），以及所用模型的访问权限。

#### 需要核对的地方
- **Gateway 模式**：Gateway 上 KB 工具的实际名称和参数以 `list_tools_sync()` 打印出来的为准。另外这个模式只把一般政策检索换成了 Gateway 工具，`check_return_eligibility` 取条款仍然直接调 Retrieve。如果要全部走 Gateway，告诉我工具名，我来改。
- **中文检索效果**：检索语句写在 `CLAUSE_QUERY` 里，召回效果取决于 KB 的 embedding 模型和切块方式。如果召回到的段落不对，可以调整检索语句，或者给文档加 metadata（如 `clause_id=3.2`），用 filter 精确取回。

### 6.4 KB 检索加上了 metadata filter，现在会按条款 ID 精确取回原文。

和上一版一样，**这次也只检查过语法，没有连真实的 KB 跑过**。

- 代码：[return_agent_strands_kb.py](src/return_agent_strands_kb.py)
- KB 文档：放在 `artifacts/kb_policy_docs/` 下，共 4 个文件。原来的整篇政策拆成了两个条款文件，每个条款各配一个 `.metadata.json`。
  - [return-policy-2026-sec3.2.md](src/return-policy-2026-sec3.2.md) 和它的 [.metadata.json](src/return-policy-2026-sec3.2.md.metadata.json)
  - [return-policy-2026-sec3.5.md](src/return-policy-2026-sec3.5.md) 和它的 [.metadata.json](src/return-policy-2026-sec3.5.md.metadata.json)

#### 改了什么

**1. 精确取条款**
规则引擎判断出该用哪个条款后，检索时会带上下面这个 filter，只返回这一个条款：
```python
{"andAll": [
  {"equals": {"key": "clause_id",      "value": "3.2"}},
  {"equals": {"key": "category",       "value": "footwear"}},
  {"equals": {"key": "issue_type",     "value": "non_quality"}},
  {"equals": {"key": "policy_version", "value": "2026"}}]}
```
- 这样语义相近的 §3.2 和 §3.5 不会再被搞混，也不会取到旧版本的政策。
- 去掉了相关度阈值：filter 已经精确限定了范围，不需要再按分数筛。
- 一个条款如果被切成了多块，会把这些块拼起来一起返回。

**2. filter 没命中时不降级**
如果按 filter 查不到结果，函数会如实返回"未找到 clause_id 和版本对应的条款，需人工核实"，不会退回到不带过滤的语义召回。这样可以避免把别的条款当成依据，适合合规要求严的场景。

**3. 一般政策咨询**
`search_policy` 默认按 `policy_version` 过滤，模型也可以额外传 `category`（如 footwear 或 apparel）缩小范围。

**4. 版本切换**
用 `POLICY_VERSION` 环境变量切换政策版本。上线新政策时，上传带新版本号的文档就行，旧版本留在 KB 里方便追溯。

#### 使用步骤
```bash
aws s3 sync artifacts/kb_policy_docs/ s3://<kb-bucket>/policy/
aws bedrock-agent start-ingestion-job --knowledge-base-id <KB_ID> --data-source-id <DS_ID>
export KB_ID=<KB_ID> POLICY_VERSION=2026
python return_agent_strands_kb.py
```

#### 注意事项
- **向量库要支持 metadata 过滤**：OpenSearch Serverless、S3 Vectors 和 Aurora pgvector 都支持。如果用 S3 Vectors，metadata 要设为 filterable。
- **切块策略**：每个条款单独成文件之后，建议在 KB 数据源上选择 "No chunking" 或较大的 chunk，让一个条款完整落在一个块里。
- **Gateway 模式**：上一版提到的限制仍然存在。这个模式下，取条款这一步还是直接调 Retrieve。Gateway 的 KB 工具是否支持传 filter 参数，要看 `list_tools_sync()` 返回的 schema。

### 6.5 打包部署到 AgentCore Runtime

我把退货 Agent 打包成了可以部署到 AgentCore Runtime 的项目，放在 `artifacts/return_agent_runtime/` 下。部署说明见 [AgentCore-Deploy-README.md](src/AgentCore-Deploy-README.md)。

**目前只检查过 `app.py` 的语法，没有部署过，也没有在本地跑过。** 这个环境装不了 AgentCore 的 SDK，也没有你的 AWS 凭证。另外，部署命令和参数是我按 AgentCore starter toolkit 的写法写的，没有对照最新文档核对，执行前请用 `agentcore --help` 确认一下。

#### 包含哪些文件

| 文件 | 作用 |
|---|---|
| [app.py](src/app.py) | Runtime 入口。每个 session 复用同一个 Agent，所以支持多轮对话 |
| return_agent_strands_kb.py / return_ontology_demo.py | 上一版的 Agent 和规则引擎，直接复制过来，没有改 |
| requirements.txt | 依赖：bedrock-agentcore、strands-agents、boto3、mcp |
| kb_model_policy.json | 执行角色需要追加的权限：InvokeModel 和 KB Retrieve |

#### 部署三步

```bash
agentcore configure -e app.py -r us-east-1
agentcore launch --env KB_ID=<KB_ID> --env POLICY_VERSION=2026
aws iam put-role-policy --role-name <执行角色> --policy-name ReturnAgentKB \
  --policy-document file://kb_model_policy.json
```

部署好后，用同一个 `--session-id` 连续调三轮：先问"跑鞋挤脚能退吗"，再回答"没穿过"，最后说"帮我申请"。完整的测试命令在 README 里，还包括一个用 bob 的身份查 alice 订单的越权测试。

#### 上生产前必须改的

- **用户身份**：现在 Demo 允许在请求里直接传 `user`，只能用来测试。生产环境要在 Runtime 上开启 JWT 鉴权，从 token 里取用户身份，并设置 `ALLOW_PAYLOAD_USER=false`。不改的话，任何人都能冒充别人查订单。
- **会话记忆**：现在存在进程内的字典里，Runtime 回收实例后就没了，要换成 AgentCore Memory。
- **可观测性**：要先开启 CloudWatch Transaction Search，否则看不到 Agent 的调用链路。注意，开启之前创建的会话之后也查不到。
- **订单数据和退款**：订单数据要换成真实的订单库或 AWS Context，退款要通过 Gateway 调 OMS，并加人工审批。