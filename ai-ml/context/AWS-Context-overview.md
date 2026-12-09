# AWS Context 整体介绍：让 Agent 懂业务、口径一致、结果可追溯

信息截至 2026-12-09。AWS Context 于 **2026-12-01 正式发布（GA）**。本文依据官方 [What's New 公告](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-context-is-now-generally-available/)、[用户指南](https://docs.aws.amazon.com/context/latest/userguide/what-is-service.html)、[定价页](https://aws.amazon.com/data/context/pricing/)、[Amazon 新闻稿](https://www.aboutamazon.com/news/aws/aws-context-launches-free-context-graph-creation)和[客户页](https://aws.amazon.com/data/context/customers/)整理。

标注说明：**[文档]** 来自官方用户指南或 API 参考；**[公告]** 来自 What's New 公告；**[新闻稿]** 来自 Amazon 新闻稿；**[定价页]**、**[客户页]**、**[博客]**（AWS Summit 纽约预告博客）指对应页面；**[归纳]** 是我的整理；**[未核实]** 表示我没能在公开页面里找到出处。

与本目录另一篇的分工：[AWS Context 与 Knowledge Base 的差异和集成](AWS-Context-and-KnowledgeBase.md)讲选型和退货场景的本体样例；本文讲服务本身。真实测试见 [hands-on/](hands-on/README.md)，结论汇总在本文第 13 节。

## 1. 一句话和核心数字

AWS Context 把术语、指标、数据关系和规则组织成一张共享的 **Context Graph（上下文图谱）**，Agent 通过 MCP 或 API 查询这张图，而不是每个 Agent 各自维护一堆提示词、Markdown 和技能文件。它想解决三件事：Agent 不懂业务口径、各 Agent 的知识无法复用、Agent 的结果缺少治理和追溯。

| 方面 | 要点 | 出处 |
|---|---|---|
| 准确性 | BBVA 在贷款违约风险任务上，Agent 准确率从 54% 提升到早期测试的 89%，纠正后达 97% | [新闻稿]、客户页 |
| 内部验证 | Amazon 内部版本运行超过一年，图谱含 900 多万个节点、超过 100 万个仪表板和数据集；测试中 Agent 找到正确仪表板的频率提升 40% | [新闻稿] |
| 复用 | 一张图谱通过 MCP 供 AgentCore、Quick、Strands、Claude Code、Kiro 等使用 | [公告] |
| 治理 | 按调用者身份过滤，变更经 Curation Policy 审核，每个答案可追溯到来源 | [公告]、[文档] |
| 成本 | AWS 一方结构化数据源建图和存储免费；Agent 操作 $0.04 / agent unit，首 30 天有 3,750 个免费额度 | [定价页] |
| 区域 | 美国东部（弗吉尼亚北部）、美国西部（俄勒冈）、欧洲（爱尔兰） | [公告] |

## 2. 它要解决的问题

[新闻稿] 对现状的描述：企业今天用 Markdown 文件、steering 文件、提示词或 Agent 技能给 Agent 提供业务背景，每份都是为单个 Agent 手写的，业务一变就要更新，难以扩展；自建上下文图谱则成本高、周期长、需要专门技能，建好后也很难跟上业务，Agent 在使用中学到的东西不会沉淀，每个 Agent 都从零开始重复同样的错误。

BBVA 的例子是典型：Agent 只有原始数据时，问"贷款的平均违约风险"得到的是简单平均，只有 54% 的答案正确，因为"按贷款金额加权"这类规则写在政策文档里和少数专家的脑子里 [客户页]。

**[归纳]**：这类问题不是模型能力不足，而是"口径"没有被任何一个系统显式表达。AWS Context 的做法是把口径变成图里的节点和规则，让所有 Agent 共享。

## 3. 核心概念

### 3.1 四类资源 [文档]

| 资源 | 作用 | 要点 |
|---|---|---|
| **Agent Context** | Agent 查询的对象，一个有独立 ARN 的顶层资源 | 每个账号最多 20 个；图谱由数据节点、本体类型节点和 AWS Context 推导出的节点构成 |
| **Connection** | 连接到一个数据源，并携带访问该源所需的角色和授权配置 | 可跨多个 Agent Context 复用；一个 Agent Context 最多绑定 20 个；一个 AWS Context 连接通常引用一个或多个 Glue 连接 |
| **Ontology（本体）** | 定义业务领域的实体类型、属性和关系，并映射到物理数据 | 可自带（OWL / RDF 的 Turtle 格式）或让 AWS Context 从数据中诱导生成；另有三个系统本体：Enterprise、Business Process、Data |
| **Curation Policy** | 决定每个变更是自动应用、转人工审核还是丢弃 | 单一的图谱质量控制点，从全自动到全手动都有 |

### 3.2 几个容易混的词 [文档]

- **Ingestion（摄取）**：把源数据读进图谱。结构化源（如 Glue Data Catalog）直接按库、表、列摄取成节点，不需要抽取。
- **Extraction（抽取）**：只用于非结构化文本，从文档里抽出实体和关系。
- **Linking（链接）**：把本体里的业务概念（如 Customer）连到物理数据（表、列或抽取出的实体），不分析文本，两条路径都适用。
- **Data mapping**：一个 Connection 加一个或多个本体，产出一张子图；多个映射通过共享的本体类型被链接成一张整合的图。
- **Changeset / Curation proposal**：任何变更（摄取、分析、一次性导入、API 更新、反馈）都表示为 changeset，由 Curation Policy 判定后要么直接生效，要么成为待审核的 proposal。

## 4. 架构与端到端流程

### 4.1 四层架构 [文档]

自上而下：**消费层**（Kiro、Quick、AgentCore、Strands 和任何 MCP 客户端）→ **接口层**（Agentic Search API、MCP 工具、AgentCore Gateway target）→ **AWS Context 服务本身**（摄取与抽取、子图链接、Curation Policy 闸门、按身份限定范围）→ **数据源层**（Glue Data Catalog、第三方目录、Bedrock Managed Knowledge Base、第三方应用、文档）。

图谱存储由 Amazon Neptune Analytics 托管，不需要自己建 Neptune 图 [文档]。AWS Context 不把数据搬出源系统，只索引元数据和文档；需要数据本身时才直接查询源 [文档]。[AWS Summit 纽约的预告博客](https://aws.amazon.com/blogs/machine-learning/context-intelligence-for-your-data-and-ai-agents-at-scale/)还提到，关键元数据会以 Apache Iceberg 格式发布到 S3，可用 Athena、Redshift、Spark 查询；这点在 GA 文档里的具体形态本文没有核实。

### 4.2 五步生命周期 [文档]

1. **连接数据源**：Connection 是独立资源，可以限定到特定表或文档类型。
2. **摄取与连接配置**：结构化源按 schema 摄取；非结构化源经本体引导的抽取。通常在源变化时自动运行，或按计划（如每天重建 SharePoint 索引），也可以手动同步。
3. **迭代构建与治理**：持续发现跨数据集的 join 路径、跨源的实体消解、矛盾检测，并从已完成的 Agent 会话中挖掘缺口；信号来自你提供的指令文件、查询日志、数据字典；通过"权威排序"让回答偏向最可信的数据。
4. **验证质量**：用控制台里的聊天 Agent 和 Agent Context Evaluation 在放给 Agent 之前验证。
5. **Agent 消费**：通过 MCP 工具、Agentic Search API 或 AgentCore Gateway target；每个请求按调用者的身份和凭证限定范围。

## 5. 数据源

| 类别 | 内容 | 状态 |
|---|---|---|
| AWS 结构化源 | Glue Data Catalog（主要入口），以及它前面的 Aurora、RDS、Redshift、DynamoDB、Athena、S3（通用桶和表桶） | GA，建图和存储免费 |
| 非结构化源 | Bedrock Managed Knowledge Base（背后可接 SharePoint、OneDrive、Google Drive、Confluence），以及上传的文档 | GA，按标准费率计费 |
| 第三方应用 | 公告列出 Salesforce 等 | 公告未单列为 preview |
| 第三方目录 | Snowflake、Databricks（Unity Catalog、Horizon） | preview；ClickHouse"即将推出" [新闻稿] |
| 元数据与血缘 | Glue Data Catalog 新增的业务元数据、血缘（含 EMR、Glue Spark 作业和 SageMaker AI 训练） | preview [新闻稿] |
| 代码仓库 | Context for code | 预计明年初 [新闻稿] |

[公告] 同时说明：本体、从 Agent 反馈中学习，以及到 SageMaker AI、AWS 流式服务、Databricks、Snowflake 等的连接目前是 preview。选用前请按 preview 对待，不要放进生产的关键路径。

## 6. 让 Agent 用起来

### 6.1 MCP 服务器 [文档]

- 端点：`https://context-mcp.<region>.api.aws/mcp`，MCP Streamable HTTP，由 AWS 托管，无需部署；一个 Region 的所有 Agent Context 共用，每次调用在 `agentContextId` 参数里指定。
- 工具名为 `context___<操作>`（三个下划线）：

| 工具 | 用途 |
|---|---|
| `SearchAgentContext` | 在图里搜索实体 |
| `TraverseAgentContext` | 返回某个实体的邻居 |
| `AgenticRetrieve` / `AgenticRetrieveStream` | 回答一个问题（后者带进度通知） |
| `ExecuteSql` | 对 Glue Data Catalog 的表执行一条只读 SQL |
| `RetrieveKnowledgeBase` | 以调用者自己的权限从 Bedrock KB 取回段落 |
| `GetAgentContext`、`ListAgentContexts` | 读取 Agent Context |
| `CreateChangeSet` 等 5 个、`ListCurationProposals` 等 4 个 | 读写 changeset、处理 curation proposal |
| `PutTrace` | 提交 Agent 的会话轨迹用于分析 |

- **分页陷阱**：`tools/list` 分页返回，第一页只有 4 个工具加一个 `nextCursor`。客户端如果不跟随游标，就只能看到这 4 个，无法搜索、遍历或执行 SQL。每个工具的 schema 里还有一个 `Region` 参数，只为兼容旧版本保留，服务端会忽略。
- **认证**：请求用 SigV4 签名，服务名为 `context-mcp`（AWS SDK 里是 `context`）；`mcp-proxy-for-aws` 可以替你签名。
- 官方给出的 Claude Code 接入命令：

```bash
claude mcp add agent-context \
  --env AWS_PROFILE=<my-profile> --env AWS_REGION=us-east-1 \
  -- uvx mcp-proxy-for-aws https://context-mcp.us-east-1.api.aws/mcp \
  --service context-mcp --region us-east-1
```

其他 MCP 客户端（如 Kiro）把同样的配置写进各自的 MCP 配置文件即可。

### 6.2 检索方式 [文档]

| 方式 | 说明 |
|---|---|
| Agentic retrieval | 由 AWS Context 自己的检索 Agent 拆解复杂问题，搜索图谱并沿关系遍历，读取业务规则、指标和技能，以及 KB 段落，然后生成带来源的答案 |
| Search / Traverse | 底层 API，自带 Agent 框架时用，检索过程自己控制 |
| ExecuteSql | 直接对 Glue 表跑只读 SQL |
| AgentCore Gateway target | 接入 AgentCore 的 Agent |
| AWS Quick | Quick 可以把 Agent Context 作为知识源 |

### 6.3 反馈回路 [文档]

外部 Agent 可以用 `PutTrace` 提交会话轨迹；这些轨迹作为反馈用来改进图谱。该能力目前是公开预览。

## 7. 治理

### 7.1 两个互相独立的控制 [文档]

| 控制 | 管什么 | 注意 |
|---|---|---|
| **IAM 权限和资源策略** | 谁能访问 Agent Context、能做什么 | 管访问，不在审核回路里 |
| **Curation Policy** | 哪些变更能进入图谱 | 管变更，不是访问控制；有读取权限不等于能改，审核变更也不等于授予访问 |

### 7.2 身份感知 [文档]

- 每次调用以签名的那个 IAM 身份执行，不能在工具参数里指定另一个用户。想要"按终端用户"的结果，需要用携带该用户可信身份的会话来签名，例如 IAM Identity Center 会话（trusted identity propagation）。
- `context-mcp:InvokeMcp` 控制能否使用 MCP 端点，默认允许；显式 Deny 会阻断。之后还要检查具体工具对应的 `context:` 动作。
- 跨账号调用需要 Agent Context 所有者在资源策略里授权，并在 `agentContextId` 里传完整的 ARN。
- 数据源本身有权限时（如 Lake Formation 细粒度访问控制），AWS Context 遵从这些权限；非结构化源的文档 ACL 如何处理，见用户指南的 Source ACLs 一章和[差异文档](AWS-Context-and-KnowledgeBase.md)。

### 7.3 可追溯 [文档]

每个答案都给出来源：用了哪些数据、文档、关系和路径，审计和合规团队可以从头回放。示例：理赔 Agent 给出批准水损理赔的结论，并引用具体的保单条款和附加条款，审计员可以逐步复核。

## 8. 定价 [定价页]

| 项目 | 价格 | 说明 |
|---|---|---|
| 建图与存储：AWS 一方结构化数据服务 | 免费 | 节点数不限；包括 Aurora、RDS、DynamoDB、Redshift、Athena、S3（通用桶、表桶）等 |
| Agent 操作（建图、检索、治理、反馈） | $0.04 / agent unit | 按每次 agentic 操作计，agent unit 代表 Agent 执行操作所用的推理和计算量，按秒计费 |
| 图存储：其他来源 | $5 / GB-month（内存存储） | 按图的大小计，按小时计费 |
| 试用 | 3,750 个 agent unit | 一次性，开通后前 30 天 |

3,750 个 agent unit 如果全部用在一种操作上，大约相当于：2,700 次带答案生成的 agentic 检索，或 20,000 次图搜索，或 125,000 次图遍历 [定价页]。实际消耗取决于响应模式和工作负载。

**[归纳]**：一次 agentic 检索约 1.4 个 agent unit（3,750 ÷ 2,700），也就是约 $0.06；纯搜索和遍历便宜得多。成本主要由"问了多少次复杂问题"决定，而不是数据量。入门阶段数据都在 AWS 一方源时，只有 agent unit 这一项真正花钱。

示例控制台入口会创建 Bedrock Managed KB、两个连接和一个 Agent Context，以及它们用到的 S3 桶、Glue 库和 IAM 角色，这些要付费直到删除 [文档]。

## 9. 客户证据与数据口径

| 客户 | 结果 | 出处与口径 |
|---|---|---|
| BBVA | 违约风险任务：54% → 89%（早期测试）→ 97%（纠正后）；Agent 遇到未定义的概念会提问，而不是猜 | 客户页与新闻稿，客户自述，早期测试 |
| Amazon（内部） | 找对仪表板的频率提升 40%；图谱 900 万+ 节点、100 万+ 仪表板和数据集，每天数百万次查询 | 新闻稿，内部测试 |
| 3M | 供应链、财务、全球业务服务共用一个对销售订单数据的受治理定义；预览期间 top 问题的准确率翻倍，每个答案可追溯到认证来源 | 新闻稿，客户自述 |
| NTT DATA | 1 小时接通多表查询、30 分钟内建图，速度为手工配置的 5 倍，Token 成本约降 30% | **[未核实]**：来自你提供的发布摘要，我在上述公开页面里没有找到 |
| 国泰 | 连接 21 个流程节点后，Agent 在 10 分钟内识别合规风险及所需控制 | **[未核实]**：同上 |

**使用提醒**：以上都是供应商或客户的自述数据，没有公开的评测方法和样本量。BBVA 的 89% 是早期测试，97% 包含专家纠正之后的结果，两者不能混用。想验证自己场景的效果，应该用自己的问题集做对照，我们的小规模实测见第 13 节。

## 10. 适合与不适合

**[归纳]**，依据官方用例表 [文档]：

| 适合 | 例子（官方用例） |
|---|---|
| 口径容易被误解的结构化数据，多个团队或 Agent 要用同一套定义 | 3M 的销售订单、BBVA 的加权风险 |
| 答案横跨多个系统、需要关系和规则才能回答 | 零售里"东北区销量为什么下降 12%"：关联销售、库存和促销日历 |
| 决策有监管或财务风险，需要解释和审计 | 保险理赔引用具体条款 |
| 要把专家的纠正沉淀下来，让所有 Agent 受益 | 供应链里两个编号其实是同一零件 |

| 需要谨慎 | 原因 |
|---|---|
| 数据只在三方目录或需要 preview 能力 | Snowflake、Databricks、本体、反馈学习目前是 preview |
| 只要查询文档原文 | 直接用 Bedrock Knowledge Base 更简单，见[差异文档](AWS-Context-and-KnowledgeBase.md) |
| 区域在三个之外 | 目前只有 us-east-1、us-west-2、eu-west-1 |
| 数据规模大、非 AWS 一方源占多数 | 图存储按 $5 / GB-month 计费，要先估算图的大小 |

## 11. 上手路径

1. **用示例数据体验**：控制台 Overview → Quick create → "Create context with sample data"。会创建一个小型网店（客户、订单、产品、付款、物流，以及店铺政策和客服聊天记录），几分钟后变为 Active；官方教程用 MCP 问"哪位客户下单最多"，答案是 Harper Johansson，9 单 [文档]。结束后在控制台删除 `agent-context-sample`。
2. **接自己的数据**：先从 Glue Data Catalog 建一个 Connection 和 Agent Context（免费路径），用聊天 Agent 验证，再逐步加文档（Bedrock KB）和本体。
3. **接 Agent**：给调用方的 IAM 身份授予最小的 `context:` 动作，例如只授予检索类的 5 个动作：

```json
{
  "Effect": "Allow",
  "Action": [
    "context:SearchAgentContext",
    "context:TraverseAgentContext",
    "context:AgenticRetrieve",
    "context:AgenticRetrieveStream",
    "context:ExecuteSql"
  ],
  "Resource": "arn:aws:context:us-east-1:ACCOUNT:agent-context/<id>"
}
```

   `AgenticRetrieve` 和 `AgenticRetrieveStream` 是两个独立的动作；`RetrieveKnowledgeBase` 还要另外授予对应 KB 的 `bedrock:Retrieve` [文档]。
4. **上线前**：设置 Curation Policy、用 Agent Context Evaluation 做质量验证、检查资源策略和 Lake Formation 权限。

## 12. 与相关服务的关系

| 服务 | 关系 |
|---|---|
| Glue Data Catalog | 主要结构化源；业务词汇、血缘、业务元数据通过它进入图谱 |
| Bedrock Managed Knowledge Base | 非结构化源；KB 同步一次就推送给 AWS Context 抽取，详见[差异文档](AWS-Context-and-KnowledgeBase.md) |
| Neptune Analytics | 托管的图存储，不需要自己建 |
| AWS Quick | 可以把 Agent Context 作为知识源 [文档]；AWS Context 沿用了 Quick 背后的知识图谱技术，把个人知识图谱扩展成组织级的共享图谱 [博客] |
| AgentCore | 通过 Gateway target 或 MCP 接入 |
| Lake Formation / IAM | 身份与细粒度权限的来源，AWS Context 遵从这些权限 |
| Context Ontology Accelerator | 开源工具，用它构建的本体可以直接导入 AWS Context（preview）[新闻稿] |

## 13. 实测结论（2026-12-09，us-east-1，n 很小）

在个人实验账号里用 API 做了一次端到端测试：自建 500 笔贷款、120 个客户的两张 Glue 表，把三条隐藏业务规则（按金额加权的违约率、排除核销贷款、活跃客户的 12 个月口径）写进表和列的描述，再经 MCP 提问。完整过程、脚本和原始输出见 [hands-on/README.md](hands-on/README.md)，测试结束后所有资源已清理并核对。

| 测试 | 结论 | 要点 |
|---|---|---|
| 建图 | 部分通过 | Agent Context 约 68 秒变 ACTIVE，但图谱内容约 8 分钟后才可搜索；API 不返回节点数、关系数和摄入告警 |
| MCP 接入 | 通过 | 共 18 个工具，`tools/list` 分页 4 + 14；搜索 0.5 秒、遍历 0.7 秒、SQL 约 1 秒、agentic 检索约 9 秒 |
| 准确率（12 题） | 通过 | 只有无描述的 schema 加 SQL：普通题 6/6，规则题 0/6（6 个错答都等于朴素算法的值）；经 AgenticRetrieve：12/12 |
| 身份与治理 | 通过 | 4 个 IAM role 的允许 / 拒绝矩阵符合预期；没有 Glue / S3 权限的调用者拿不到数据 |
| 策展闭环 | 通过 | 默认策略下变更立即发布；加 Cedar 策略后进入待审，accept / reject 都生效，答案随之变化 |
| Agent 端到端 | 通过 | Bedrock Converse agent 经 MCP 答对规则题 |
| 成本 | 估算 | 响应里没有 agent unit 字段；约 45 个单位（约占免费额度 1.2%），含 Bedrock 总计低于 $2.5 |

**怎么解读：**

- **价值在"自动送达"，不在"更聪明"。** 对照条件里，把三条规则文字直接贴进提示词，同一个模型也是 12/12。所以在这个两表小图谱上，AWS Context 的作用是自动把 Glue 描述送到 Agent 面前，并替它完成检索和 SQL，不是答案比"拿到规则的模型"更准。大 schema、多团队共用口径时的收益本测试没有覆盖。
- **没有复现 BBVA 的数字**，也不对其作判断。
- **权限边界清楚。** Agent 的数据权限来自调用者凭证；但图谱元数据（表名、列名、描述）只受 `context:` 动作控制，所以描述里不要放敏感信息。
- **没测的：** Bedrock 知识库源、Glue 业务术语表、Lake Formation 行列级权限、IAM Identity Center 身份传播、跨账号、自定义本体、配额、真实账单。

**文档与实际行为的差异（最值得先看）：**

1. 内置本体 ID 必须写成 ARN `arn:aws:context:us-east-1::ontology/data`；按文档写 `data` 会报一个误导性的"自定义本体只支持 Bedrock KB 连接"错误。
2. 连接 scope 选库要用 `glueDatabase`；Glue 账号级 catalog discovery 要先设成 `OPTED_IN`，这是账号级开关，测完记得恢复。
3. `ExecuteSql` 不经过 Athena，表要写成带双引号的完整 Glue 表 ARN；工具说明里的结果上限是 5 MiB、最多 50,000 行。
4. IAM 拒绝统一表现为 `DependencyFailedException` 加 403；调用者没有数据权限时，`AgenticRetrieve` 仍返回 HTTP 成功，错误写在答案文本里，Agent 框架需要自己判断。
5. `PutTrace` 要先在 Agent Context 上启用 trace analysis。

## 14. 局限与待确认

- 本体、反馈学习、第三方目录连接、元数据与血缘发现都是 preview；Context for code 尚未发布。
- 客户数据均为自述，NTT DATA 与国泰的数字未能在公开页面核实。
- 区域目前只有 3 个；每个账号最多 20 个 Agent Context。
- agent unit 的实际消耗取决于工作负载，上文的单次成本是按定价页数字推算的。
- Iceberg 格式发布元数据等能力出自预告博客，GA 文档中的细节本文没有逐项核对。

## 15. 参考资料

- [AWS Context is now generally available（What's New，2026-12）](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-context-is-now-generally-available/)
- [AWS Context 用户指南](https://docs.aws.amazon.com/context/latest/userguide/what-is-service.html)、[API 参考](https://docs.aws.amazon.com/context/latest/APIReference/Welcome.html)
- [AWS Context 定价](https://aws.amazon.com/data/context/pricing/)、[客户页](https://aws.amazon.com/data/context/customers/)
- [Amazon 新闻稿：AWS Context makes AI agents more accurate with free graph creation](https://www.aboutamazon.com/news/aws/aws-context-launches-free-context-graph-creation)
- [Context intelligence for your data and AI agents at scale（AWS Summit 纽约预告博客）](https://aws.amazon.com/blogs/machine-learning/context-intelligence-for-your-data-and-ai-agents-at-scale/)
- [The AWS Context MCP server](https://docs.aws.amazon.com/context/latest/userguide/mcp-server.html)、[MCP 认证与身份](https://docs.aws.amazon.com/context/latest/userguide/authentication-and-identity-for-mcp.html)
