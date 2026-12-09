# AWS Context 实测：贷款组合场景（Glue 结构化数据源）

> 目标：在个人实验账号里，用 API 把一个小型贷款数据集接入 **AWS Context**（2026-12-01 GA），验证它的四个主张：业务规则问答更准、一个图谱可被多个 Agent 经 MCP 复用、按调用者身份鉴权且可治理、以及定价。所有结论都来自本目录脚本的真实运行，原始输出见 `results/`（账号 ID 已替换为 `ACCOUNT`）。

## 1. 环境

| 项 | 值 |
|---|---|
| 区域 | us-east-1 |
| 日期 | 2026-12-09 |
| SDK | boto3 / botocore 1.44.21（含 `context` 服务，API 版本 2022-07-26，协议 smithy-rpc-v2-cbor）；`mcp` 1.28.0 |
| Python | 3.13.5，用户已有 venv |
| 模型 | `us.anthropic.claude-sonnet-4-6`（Bedrock Converse，temperature 0） |
| 数据源 | Glue Data Catalog（2 张 Parquet 表，S3）；未接 Bedrock 知识库 |
| 账号 | 个人实验账号（ID 不入库） |

**venv 变更记录（可回滚）**：按用户要求，在已有 venv 中升级。变更前 `boto3 1.43.34 / botocore 1.43.34 / mcp 1.28.0 / pandas 2.3.1 / pyarrow 23.0.1`（`results/venv_before.txt`）。变更后 boto3/botocore 为 1.44.21，其余未动。回滚：`pip install boto3==1.43.34 botocore==1.43.34`（pip 可能同时更新了 s3transfer 等传递依赖，未单独记录）。

## 2. 测试架构

```
00_make_data.py  → data/*.parquet (500 loans, 120 customers, seed 42) + results/ground_truth.json (pandas)
01_setup.py      → S3 bucket / Glue DB+2 tables(规则写在 Comment) / Athena WG / IAM ingestion role
                   → CreateConnection(GLUE_DATA_CATALOG, scope=glueDatabase) → CreateAgentContext(ontology=data)
02_mcp_client.py → SigV4 签名的 MCP Streamable HTTP 客户端（mcp_sigv4.py）
03_accuracy.py   → 12 题，条件 A / B / C
04_governance.py → 4 个 IAM role × MCP 工具的 allow/deny 矩阵
05_curation.py   → ChangeSet + 策展策略 + 提案 accept/reject；05b_puttrace.py
06_agent_mcp.py  → T7：Bedrock Converse agent 通过 MCP 调用 Context
99_cleanup.py    → 全量清理并校验
```

隐藏业务规则（原始数据看不出）：

- **R1** 平均违约风险 = 按 `amount` 加权的违约率 `SUM(amount*default_flag)/SUM(amount)`，不是 `AVG(default_flag)`。
- **R2** 敞口（exposure）只统计 `written_off_flag = 0` 的贷款。
- **R3** 活跃客户 = 至少有一笔 `status='OPEN'` 且 `opened_date` 在参考日 2026-12-01 之前 12 个月内的贷款。

规则放置方式：写进 Glue 表 `Description` 和列 `Comment`（Context 的 Glue 连接会摄入表/列的名称与描述）。没有走 Glue 业务术语表、元数据表单、自定义本体或知识库路径。
T3 的条件 A 只看到不含描述的 schema，所以 A 看不到规则。这是设计如此，见下文对 C 条件的说明。

## 3. 做了什么（步骤）

1. `sts get-caller-identity` 确认账号；生成数据，pandas 算出标准答案。
2. 建 S3 桶、Glue 库表、Athena 工作组、ingestion role。Glue 账号级 `catalog discovery` 原来是 `OPTED_OUT`，Glue 连接要求 `OPTED_IN`，因此**临时改成 OPTED_IN，清理时恢复为 OPTED_OUT**（这是唯一一处改动了非本次创建的资源，且已恢复）。
3. `CreateConnection`（无 `accessConfig`，即用调用者凭证读数据）→ `CreateAgentContext`。
4. 摄入完成后跑 MCP、准确率、治理、策展、agent 测试。
5. 99_cleanup 清理并校验。

## 4. 结果总览

| 测试 | 结论 | 证据 |
|---|---|---|
| T1 构建 | **PARTIAL** | 状态 ACTIVE 用时约 68 秒，但图谱内容约 7 分钟后才可搜索；`GetAgentContext` 不返回节点/关系计数，也没有摄入告警字段 |
| T2 MCP 访问 | **PASS** | 18 个工具，分页 4 + 14；Search/Traverse/ExecuteSql/AgenticRetrieve/AgenticRetrieveStream 均调通 |
| T3 准确率 | **PASS（小样本）** | A 6/12，B 12/12，C（对照）12/12 |
| T4 身份与治理 | **PASS** | allow/deny 矩阵符合预期；无 Glue/S3 权限的调用者拿不到数据 |
| T5 策展闭环 | **PASS / PutTrace BLOCKED** | ChangeSet 默认策略下立即发布；加策略后进入 PENDING，accept/reject 均生效，答案随之变化；PutTrace 需要先开 trace analysis |
| T6 成本与限制 | **PARTIAL** | 响应里没有 agent-unit 用量字段，Cost Explorer 暂无数据，只能按定价页估算；20 个 Agent Context 配额未测 |
| T7 Agent 端到端 | **PASS** | Converse agent 经 MCP 回答 Q12，答案 8，与标准答案一致 |

### T1 构建

| 项 | 观察 |
|---|---|
| 连接 | 1 个 `GLUE_DATA_CATALOG` 连接，scope 为 `glueService=GLUE` + `glueDatabase=ctxtest_loans`，创建即 `ACTIVE` |
| Agent Context | 本体 `arn:aws:context:us-east-1::ontology/data`（内置 Data 本体，版本 2.2.13）；CREATING → ACTIVE 约 68 秒（`results/t1_build.json`） |
| 图谱可见时间 | ACTIVE 之后搜索仍为空，约 6.5 分钟后才出现节点（总计约 8 分钟） |
| 节点（经 SearchAgentContext 枚举） | 20 个：1 database、2 table、13 column（9+4）、2 lineage dataset、2 lineage job |
| 关系 | 没有计数接口；Traverse 能看到 table→column 等边 |
| 摄入告警 | API 无此字段，无法确认 |
| 摄入的业务含义 | 表和列的描述被带入图谱，AgenticRetrieve 能原样复述 R1–R3 |

### T2 MCP

端点 `https://context-mcp.us-east-1.api.aws/mcp`，用 botocore `SigV4Auth` 给每个 httpx 请求签名（服务名 `context-mcp`）。

| 调用 | 延迟 | 返回形态 / 可追溯性 |
|---|---|---|
| `tools/list` | <1 s | 第 1 页 4 个（AcceptCurationProposal、AgenticRetrieve、AgenticRetrieveStream、CreateChangeSet），第 2 页 14 个，共 **18** |
| SearchAgentContext | 0.5 s | `items[]`（nodeId、entityType、score、properties），properties 里带 `aws:context:connection-arns` |
| TraverseAgentContext | 0.7 s | `items[]` 含 depth、pathEdges |
| ExecuteSql | 0.6–1.4 s | typed `columnMetadata` + `rows`；需要连接 ID 和 Glue 表 ARN |
| AgenticRetrieve | 9.3–9.5 s | `answer` + `citations[]`（字符区间 → nodeId 引用）+ `retrievedContext[]`（16–32 条）。引用指向表/列节点，**不返回执行过的 SQL 或行级来源** |
| AgenticRetrieveStream（MCP 工具） | 6.2–7.1 s | MCP 下仍是一次性返回，字段与 AgenticRetrieve 相同 |

### T3 准确率（12 题，n 很小）

容差规则（运行前固定）：计数精确匹配；金额相对误差 ≤0.5%；违约率绝对误差 ≤0.001（接受百分数写法）；Q4 要求顺序一致；Q6 要求 loan_id 完全一致且金额在容差内。

- **A**：Claude + 不含描述的 schema + 只读 Athena SQL
- **B**：`AgenticRetrieve` 直接作答
- **C**（我额外加的对照）：条件 A，再把 R1–R3 三条规则文字贴进 system prompt

| 类型 | A | B | C |
|---|---|---|---|
| 普通题 Q1–Q6 | 6/6 | 6/6 | 6/6 |
| 规则题 Q7–Q12 | 0/6 | 6/6 | 6/6 |
| 平均延迟 | 5.8 s | 7.5 s | 4.5 s |
| Token（输入/输出，合计） | 24,068 / 2,162 | 未暴露 | 22,212 / 1,779 |

A 的 6 个错误答案与"朴素算法"的值完全一致（例如 Q8 给出 0.0794，标准答案 0.2031；Q11 给出 111，标准答案 50）。明细：`results/t3_accuracy_{A,B,C}.json`。

怎么解读：

- Context 在规则题上对"没有规则的 A"有明显提升，但条件 C 说明**只要规则文字能进到模型上下文，直接贴 prompt 也能全对**。本测试里 Context 的价值是自动把 Glue 描述送到 agent 面前，并替你做检索和 SQL，而不是比"拿到规则的模型"更聪明。
- 两张表、13 列的小图谱，不足以体现大规模 schema 下规则检索的收益。n=12，不能推广。
- 这里没有复现 BBVA 的数字，也不对其作任何判断。

### T4 身份与治理

四个 role 都信任本账号 root，用 admin assume 后调用 MCP。

| 工具 | admin | `ctxtest-reader`（仅 Search + AgenticRetrieve，限定该 context ARN） | `ctxtest-denied`（显式 Deny `context-mcp:InvokeMcp`） | `ctxtest-nodata`（所有 context 动作，无 Glue/S3） | `ctxtest-dataread`（同上 + Glue/S3/LF 读） |
|---|---|---|---|---|---|
| SearchAgentContext | 允许 | 允许 | 拒绝 | 允许 | 允许 |
| TraverseAgentContext | 允许 | **拒绝** | 拒绝 | 允许 | 允许 |
| ExecuteSql | 允许 | **拒绝（IAM）** | 拒绝 | **拒绝（无数据权限）** | 允许（500） |
| AgenticRetrieve | 未测（已在别处测过） | 允许 | 拒绝 | 允许，但答案是"没权限读表" | 允许，答 500 行 |
| GetAgentContext / ListAgentContexts | 允许 | 拒绝 | 拒绝 | 允许 | 允许 |
| ListChangeSets / ListCurationProposals | 允许 | 拒绝 | 拒绝 | 拒绝 | 拒绝 |

逐字错误信息（节选，账号已脱敏）：

- reader 调 TraverseAgentContext：`DependencyFailedException - {"errorType":"UnknownError","errorMessage":"User: arn:aws:sts::ACCOUNT:assumed-role/ctxtest-reader/ctxtest is not authorized to perform: context:TraverseAgentContext on resource: arn:aws:context:us-east-1:ACCOUNT:agent-context/ac-... because no identity-based policy allows the ...","statusCode":403,...}`
- denied 角色：会话初始化就失败，`McpError: Access denied`，工具都不可调。
- nodata 调 ExecuteSql：`The query engine denied access for this query. The connection has no DataAccessRole, so the tables are read with the caller's credentials: check that the caller can read the listed tables.`
- nodata 调 AgenticRetrieve：HTTP 成功，答案文本为"I couldn't get the row count … The role `ctxtest-nodata` isn't allowed to call `glue:GetTable` …"。

结论：**"Agent 只能看到调用者有权看的数据"成立**。连接没配 `accessConfig` 时，ExecuteSql 与 AgenticRetrieve 内部查询都用调用者凭证。图谱元数据（Search/Traverse）只受 context 动作控制，nodata 角色仍能看到表名、列名、描述。因此，描述里不要放敏感信息。
未测：Lake Formation 行/列级、IAM Identity Center 用户身份传播、跨账号资源策略。

### T5 策展 / 反馈闭环

依据 `retrieval-instructions.html`：重定义业务术语的文档化路径是对节点 `https://ontology.context.aws.dev/retrievalInstruction:default` 做 `CreateChangeSet`。

| 步骤 | 结果 |
|---|---|
| 默认策略下提交"活跃客户=最近 6 个月" | `PUBLISHED`，立即生效 |
| 重问 Q11 | 答 **26**（6 个月口径的 pandas 结果也是 26），答案里还说明"表描述是 12 个月，被指令覆盖" |
| 建 Cedar 策略（forbid `PublishChangeSet` 当 `generatedBy == DIRECT_MODIFICATION`），`CreateCurationPolicyVersion` 发布，`AssociateCurationPolicy` | 状态 DRAFT → ACTIVE（version 1） |
| 提交"改回 12 个月" | `PENDING`，`ListCurationProposals(PENDING_REVIEW)` 能看到；待审期间搜索读到的仍是旧的 6 个月文本 |
| `AcceptCurationProposal`（带 `revisionId`） | `APPROVED`，指令文本变回 12 个月，重问得 **50**（与标准答案一致） |
| 再提交一条坏规则 → `RejectCurationProposal` | `REJECTED`，change set 状态为 `SUPPRESSED`，指令文本不变 |
| PutTrace | 第 1 次要求带 `accessControlConfig`；补上后报 `Trace analysis is disabled for agent context`。需先开 trace analysis 并配 role，**BLOCKED** |

### T6 成本与限制

- **用量字段**：`AgenticRetrieve` 等响应里没有 agent-unit 或 token 字段；Cost Explorer 在测试当天还没有 Context 的数据。以下为估算。
- **按定价页推算每次操作的单位数**：3,750 单位 ≈ 2,700 次带答案生成的检索 → 约 1.4 单位/次；≈ 20,000 次图搜索 → 约 0.19 单位/次；≈ 125,000 次遍历 → 约 0.03 单位/次。
- **本次调用量**：AgenticRetrieve/Stream 约 26 次，Search 约 40 次，Traverse 约 12 次，ExecuteSql 约 15 次。估算 ≈ 45 单位，约占 30 天免费额度的 1.2%；若按 $0.04/单位全价计，约 $1.8。
- **其他费用**：Bedrock 约 60k token 量级，低于 $0.5；Athena、S3、Glue 可忽略。**总计估算 < $2.5**（预算上限 $10）。Glue 结构化源的图创建与存储按定价页免费，未发现存储计费项。
- **限制**：ExecuteSql 的 MCP 工具说明写的是"结果超过 **5 MiB** 失败，最多返回 50,000 行"，与任务说明里的 8 MiB 不一致，以工具说明为准。20 个 Agent Context 配额未测试（需要创建 20 个）。20 秒 KB 检索限制未测（未接 KB）。

### T7 Agent 端到端

`06_agent_mcp.py`：Converse agent 只拿到 3 个 MCP 工具，问 Q12。它先用 ExecuteSql 摸 schema，再调 AgenticRetrieve 取业务定义，再用 SQL 计算，答 **8**（标准答案 8），总耗时 30.5 s，共 5 次工具调用。

## 5. 文档 / API 差异与坑（最有价值的部分）

1. **本体 ID 必须写 ARN**：文档说内置本体 ID 是 `data`，但 `ontologyId: "data"` 会报误导性错误 `Custom ontologies are supported only on Bedrock Knowledge Base connections`。实际要写 `arn:aws:context:us-east-1::ontology/data`（账号位置为空）。`GetOntology` 两种写法都能读到，`ListOntologies` 却返回空。
2. **连接 scope 的层级名**：文档示例只给了 `glueService`，选库要用 `glueDatabase`，写 `database` 会报错，错误信息会列出允许值。
3. **`ACTIVE` 不等于图谱已就绪**：Agent Context 约 1 分钟 ACTIVE，但内容要再等约 6.5 分钟才可搜索。没有进度、节点数、告警字段，只能轮询 Search。
4. **Glue 账号级设置**：必须先 `PutCatalogDiscovery(OPTED_IN)`，这是账号级开关，别忘了测完恢复。
5. **ExecuteSql 不用 Athena**：它用自己的查询引擎，表要写成**带双引号的完整 Glue 表 ARN**，并在 `tables` 里再列一次。写 `db.table` 会报 `Object 'CTXTEST_LOANS' not found`（未加引号的标识符会被转成大写）。Athena 工作组在整个 Context 链路里用不到，只是条件 A 需要它。
6. **错误包装**：IAM 拒绝也表现为 `DependencyFailedException … statusCode 403`，不是 `AccessDeniedException`。`context-mcp:InvokeMcp` 被拒时，错误出现在 MCP 会话初始化，信息只有 `Access denied`。
7. **AgenticRetrieve 把权限错误写进答案**：调用者没有 Glue 权限时 HTTP 仍成功，错误在 `answer` 文本里，不是 `isError`。Agent 框架需要自己判断。
8. **答案语言漂移**：策展实验里，接受提案后的重问被用法语回答（内容正确）。只出现过一次，原因未查，提示词里最好固定输出语言。
9. **无用量字段**：agent unit 只能靠定价页反推，做成本控制需要自己计数。
10. **`PutTrace`**：需要先在 Agent Context 上启用 trace analysis；没启用时报错，且第一次还要求显式 `accessControlConfig`。
11. **`mcp` Python 库**：没有先 `list_tools` 就直接 `call_tool` 会打印 `Tool … not listed by server` 警告，不影响结果。
12. **删除时机**：`CreateAgentContext` 后在 CREATING 状态调用 `DeleteAgentContext` 会报 `The context graph is not ACTIVE or was modified concurrently`，要等 ACTIVE 才能删。

## 6. 清理证据

`99_cleanup.py` 删除了 Agent Context、连接、curation policy、Athena 工作组、S3 桶（含版本）、Glue 表和库、5 个 IAM role，并把 Glue catalog discovery 恢复为 `OPTED_OUT`。校验结果（`results/cleanup.json`）：

```
agent_contexts: []   connections: []   curation_policies: []   ontologies: []
s3_buckets: []       glue_databases: []   athena_workgroups: []   iam_roles: []
glue_catalog_discovery: OPTED_OUT
```

账号里没有遗留的 `ctxtest-` 资源。

## 7. 未能验证的内容

- Bedrock 托管知识库源（非结构化）：未接入，原因是需要额外的 KB 与向量存储配置，并且按定价页非 AWS 一方结构化源要付存储费，对一个小测试性价比低。
- Glue 业务术语表、元数据表单、数据血缘的摄入效果（只测了表/列描述）。
- 自定义本体、本体归纳、实体消解、`accessConfig` 数据访问角色模式、跨账号资源策略、IAM Identity Center 身份传播。
- 配额（20 个 Agent Context）、大结果集（5 MiB / 50,000 行）、20 秒 KB 检索上限。
- 实际 agent-unit 账单（Cost Explorer 暂无数据）。
- 反馈闭环的自动部分（trace analysis 产出的提案）。

## 8. 复现

```bash
export AWS_PROFILE=<你的 profile> AWS_REGION=us-east-1
pip install "boto3>=1.44.21" mcp pandas pyarrow
python 00_make_data.py && python 01_setup.py     # 约 10 分钟（含等待摄入）
python 02_mcp_client.py && python 03_accuracy.py --only A --tag _A && python 03_accuracy.py --only B --tag _B && python 03_accuracy.py --only C --tag _C
python 04_governance.py && python 05_curation.py && python 05b_puttrace.py && python 06_agent_mcp.py
python 99_cleanup.py
```

运行状态（含账号 ID）存放在 `$CTX_STATE`（默认 `/tmp/ctxtest_state.json`），不在仓库内。`01_setup.py` 在摄入完成前不会阻塞，运行后请等约 8 分钟再跑 `02_mcp_client.py`。
