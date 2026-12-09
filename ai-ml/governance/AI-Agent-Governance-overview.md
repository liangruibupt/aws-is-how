# Agent 治理三件套：Bedrock Guardrails、AgentCore Policy 与 AWS Greenlight

信息截至 2026-12-09。三者回答的是三个不同的问题：**文本安不安全**（Bedrock Guardrails）、**这次工具调用能不能执行**（Policy in AgentCore）、**规则怎么写出来并证明它对**（AWS Greenlight）。本文先讲各自的能力，再对比，再说明在 Agent 开发和使用中分别解决什么问题、如何配合，最后给出本目录里的实测 demo。

标注说明：**[文档]** 来自 AWS 官方文档；**[公告]** 来自 What's New 或博客；**[定价页]** 来自官方定价页；**[归纳]** 是我的整理与判断；**[未核实]** 表示没有在公开页面里找到出处。

## 1. 先看结论

| | **Amazon Bedrock Guardrails** | **Policy in AgentCore** | **AWS Greenlight** |
|---|---|---|---|
| 一句话 | 检测并过滤文本里的有害内容、敏感信息、提示攻击、跑题和幻觉 | 在 AgentCore Gateway 上，用确定性的规则决定每次工具调用能否执行 | 把业务规则变成策略，用自动推理验证后再部署 |
| 管什么 | **内容**：模型输入和输出的文本 | **动作**：调用哪个工具、带什么参数、会话里之前发生过什么 | **策略本身**：起草、检查、发布、迭代 |
| 在哪里执行 | 模型调用前后，或你在任何位置调用 API | Gateway 边界，Agent 代码之外 | 不是执行点：只在设计阶段工作，执行交给 Gateway 或 Strands Box |
| 判断方式 | 分类器给出分数，部分是规则（正则、词表）；Automated Reasoning 检查是形式化验证 | 确定性：默认拒绝，forbid 优先 | 用求解器在所有可能的调用序列上证明规则成立；规则草案由编码 Agent 的模型起草 |
| 状态 | GA（2024 年起），2026 年新增 `InvokeGuardrailChecks` | GA（2026-03）；时序策略 2026-08；Guardrails 条件 2026-06 | **预览**（2026-12-01 发布） |
| 典型一句话问题 | "这段话能不能说 / 能不能放进上下文？" | "这个 Agent 现在能不能做这件事？" | "我的规则写对了吗？有没有漏洞？" |

**[归纳]**：三者不是替代关系，而是一条链上的三个环节。Guardrails 管"说了什么"，Policy 管"做了什么"，Greenlight 管"规则对不对"。只上 Guardrails，Agent 仍然可以礼貌地、没有任何违规词地退一笔 5,000 美元的款；只上 Policy，注入攻击和敏感信息泄露要靠规则里的内容信号才能挡住；没有 Greenlight，规则要靠人写、靠测试用例碰运气。

## 2. 各自的能力

### 2.1 Amazon Bedrock Guardrails

可配置的安全措施，用于检测和过滤模型输入和输出里的不良内容 [文档]：

| 过滤器 | 作用 |
|---|---|
| Content filters | 文本和图片：仇恨、侮辱、色情、暴力、不当行为（Misconduct）、提示攻击（Prompt Attack）；各类别可调强度；Standard 档还覆盖代码里的注释、变量名和字符串 |
| Denied topics | 自定义不希望出现的主题 |
| Word filters | 自定义词或短语（整词匹配，不区分大小写），含现成的脏话列表 |
| Sensitive information filters | 屏蔽或遮盖 PII（概率检测）；支持自定义正则 |
| Contextual grounding checks | 检查回答是否忠于给定来源、是否切题，用于 RAG |
| Automated Reasoning checks | 用逻辑规则验证回答的准确性，检测幻觉、给出修正建议 |

接入方式有两种：推理 API 调用时直接指定 guardrail ID 和版本；或者用 `ApplyGuardrail` API，不调用模型也能检查任意文本 [文档]。

**面向 Agent 的新能力**：`InvokeGuardrailChecks` API [公告]，让你在 Agent 循环的任意一步按需调用某几项检查，而不用先建 guardrail 资源。它无资源、只检测不拦截，返回 0 到 1 的分数（0、0.2、0.4、0.6、0.8、1.0 六档），阈值和动作由你的代码决定；提示攻击检测可以单独调用，并细分为 jailbreak、prompt injection、prompt leakage。支持内容过滤、提示攻击和敏感信息（31 类实体）。

| 价格 [定价页] | 单价 |
|---|---|
| Content filters（文本） | $0.15 / 1,000 text units |
| Denied topics | $0.15 / 1,000 text units |
| Sensitive information | $0.10 / 1,000 text units；正则免费 |
| Word filters | 免费 |
| Contextual grounding | $0.10 / 1,000 text units |
| Automated Reasoning | $0.17 / 1,000 text units / 每个策略 |
| `InvokeGuardrailChecks`：内容 / 提示攻击 / 敏感信息 | $0.07 / $0.08 / $0.10 每 1,000 text units |

1 个 text unit 最多 1,000 个字符，超出按多个计；每启用一类过滤器就按各自的单价计费 [定价页]。

### 2.2 Policy in Amazon Bedrock AgentCore

在 Gateway 上拦截 Agent 的所有工具流量，对每个请求按策略引擎里的策略求值，再决定是否放行 [文档]。

| 能力 | 说明 |
|---|---|
| 确定性执行 | 评估在 Gateway 边界进行，Agent 代码之外；默认拒绝，`forbid` 优先；不依赖 Agent 怎么实现 |
| 策略语言 | Cedar（AWS 开源的授权语言）；**Dogwood**（Cedar 的超集，也是开源语言），写 Dogwood 就不用在规则变复杂时迁移 |
| 输入条件 | 看当前请求：调用者身份、工具、资源、输入参数（如 `context.input.amount < 1000`） |
| **时序策略（temporal）** | 看同一会话里之前发生过什么：先批准后转账、限定次数、累计金额不超过预算。需要在每个请求带 `x-amzn-bedrock-agentcore-policy-session-id` 头；每个策略引擎最多 20 个时序策略，每个策略最多 3 个时序运算符，时间窗最长 24 小时 |
| **Guardrails 条件** | 在策略里调用 Guardrails：`ContentFilter`、`PromptAttack`、`SensitiveInformation` 三类，返回置信分数，策略据此放行、拒绝，或用 `suppressOutput` 抑制输出（还有 `interruptOutput`、`redactOutput`、`redactInput`）；也可以接第三方 guardrail 提供方 |
| 自然语言创作 | 用英文描述规则，服务生成候选 Cedar 策略，按工具 schema 验证，并用自动推理检查"过宽、过严、永远不可满足"的策略 |
| 两种模式 | `LOG_ONLY`（只记录会拒绝什么）和 `ENFORCE`（真拒绝），整个引擎一个开关 |
| 可观测 | 每次决策写入 CloudWatch 指标和日志；时序策略有专门的延迟指标 |

**关键限制 [文档]**：
- 只管经过 Gateway 的调用；没经过 Gateway 的调用不会被评估。
- 时序策略要求 Gateway 与所有目标在同一账号、同一区域。
- 时序规则里的计数限制只在一个会话内有效，开新会话会重新计数。
- 更新时序策略会使引擎里已打开的会话失效，需要用新会话重来；文档写的是 HTTP 409，**实测返回 HTTP 200 加 JSON-RPC 错误 `-32005`**（见第 7 节）。
- MCP 目标上的输入拒绝以 HTTP 200 加 JSON-RPC 错误 `-32002` 返回，只看 HTTP 状态会误判为成功；输出被 `suppressOutput` 抑制时则是 HTTP 403，同样是 `-32002`。

价格 [定价页]：每个授权请求 $0.000025；自然语言创作按输入 token 计 $0.13 / 1,000 tokens；每个策略引擎的前 100 个时序策略不另收授权费；用到的 Guardrails 按 Bedrock Guardrails 的费率另计。

### 2.3 AWS Greenlight（预览）

AWS Greenlight for Agents 把业务规则变成控制 Agent 能发起哪些工具调用的策略，再用自动推理验证这些策略是否做到了你想要的事 [文档]。

**怎么用**：它不是控制台服务，而是装在你的编码 Agent 里：Kiro 的 power，Claude Code 和 Codex 的插件。在项目文件夹里对编码 Agent 说 `govern my agent`，它依次走六步：选 Agent、选来源、澄清问题、做决定、审批、执行，每步会打开一个本地 HTML 页面辅助你确认 [文档][博客]。

**做了什么**：

| 步骤 | 内容 |
|---|---|
| 学习规则 | 读你给的文档（SOP、安全规程），读 Agent 已有的工具调用记录，也可以通过 AWS Context 连接的知识库读取文档；从记录里推断没人写下来的规则 |
| 起草策略 | 用 Dogwood 写成策略，由编码 Agent 配置的模型协助理解需求 |
| 澄清冲突 | 发现文档之间互相矛盾的规则，并排展示，由你决定 |
| 验证 | 最多五种检查（见下表），由 AWS 上的 Greenlight 服务用自动推理完成 |
| 审批 | 生成策略报告，你批准后才部署 |
| 部署 | 部署到 AgentCore Gateway 的策略引擎或 Strands Box；先用 log only，确认后再 enforce |
| 持续迭代 | Agent 增加新工具和数据后，从最新调用记录提出新的规则建议 |

五种检查 [文档]：

| 检查 | 做什么 |
|---|---|
| Validation（校验） | 按工具 schema 检查每条策略，策略不能引用不存在的工具或字段 |
| Simulation（模拟） | 把 Agent 已记录的工具调用回放到策略上，显示每条策略会拒绝哪些历史调用 |
| Analysis（分析） | 用自动推理找出被其他策略完全覆盖而没有作用的策略、无法被任何调用到达的工具，以及任何输入都能调用的工具 |
| Property checks（属性检查） | 对**所有可能的调用序列**验证"某件事是否可能发生"，例如"Agent 能否在没验证身份的情况下重置密码" |
| Test cases（测试用例） | 对依赖前序调用的策略，写一个遵守规则、一个违反规则的会话，检查策略分别放行和拒绝 |

检查结果有 **Verified、Verified assuming、Verified not replayed、Holds only for these spellings、Not verified、Inconclusive** 几种；每个结果都列出所依赖的假设。**Inconclusive 既不是通过也不是失败。**

**它不做什么 [文档]**：
- 不改 IAM 权限和凭证。
- 不替代运行时：策略由 Gateway 的策略引擎或 Strands Box 执行，所以即使 Greenlight 服务不可用，Agent 仍照常运行。
- 在 Gateway 上只修改自己的策略（名字以 `pb_<project id>_` 开头）和策略引擎的模式（log only 或 enforce，整个引擎一个开关），不动你原有的策略。
- 回滚只撤销最近一次的策略和引擎模式改动。

**限制 [文档]**：
- 预览期；仅支持 macOS 和 Linux，需要 Rust 来编译 Dogwood CLI。
- 区域：us-east-1、us-east-2、us-west-2、eu-central-1、eu-west-1、eu-north-1、ap-southeast-2。
- 分析器不知道 Agent 实际会发送什么输入、用户是谁、工具真实返回什么，以及策略之外的控制；所以一条 trace 只说明策略没拦住这个序列，不说明这个序列会发生。
- 单次检查的策略数量有上限：模拟最多 40 条，属性检查最多 200 条，每条策略最长 10,000 个字符。
- 编码 Agent 读到的内容（包括记录里的邮箱、卡号等）会发给它配置的模型提供方；策略和工具 schema 会发给 Greenlight 服务。
- 在 Kiro 里不要用 `--trust-all-tools`，否则批准和应用命令不会再询问你。

价格：文档只说你为用到的 AWS 资源付费（Gateway、CloudWatch Logs、S3 桶），没有单列 Greenlight 的费用 [文档]。

## 3. 三者对比

| 维度 | Bedrock Guardrails | Policy in AgentCore | AWS Greenlight |
|---|---|---|---|
| **要回答的问题** | 这段文本安全吗？ | 这个动作被允许吗？ | 这套规则对吗？ |
| **对象** | 文本（用户输入、模型输出、可选工具结果） | 工具调用的请求与响应 | 策略集合 |
| **能看到的上下文** | 单段文本；`InvokeGuardrailChecks` 带角色的多轮消息 | 调用者身份、工具、参数、会话历史（时序策略） | 工具 schema、历史调用记录、业务文档 |
| **是否确定性** | 分类器是概率性的；正则、词表是确定的 | 是 | 验证是形式化的，但草案由模型起草，验证有假设和 Inconclusive |
| **部署位置** | 模型推理或任意 API 调用点 | Gateway（Agent 之外） | 不部署，产出策略交给 Gateway / Strands Box |
| **典型输出** | 拦截、遮盖、分数 | 放行或拒绝（带策略名） | 策略、验证报告、需要决定的冲突 |
| **擅长挡住** | 有害内容、PII 泄露、提示注入、话题越界、幻觉 | 越权调用、超限额、缺审批、缺步骤、调用次数过多 | 规则里的缺口、冲突、意外的权限组合 |
| **挡不住** | 内容合规但动作越权（如礼貌地请求退款 5,000 美元） | 没经过 Gateway 的调用；不看自由文本的语义（除非用 Guardrails 条件） | 运行时本身的攻击；分析器没有建模的因素 |
| **谁来用** | 应用与安全团队 | 安全、合规、运维团队，无需改 Agent 代码 | 开发者，在编码 Agent 里完成 |
| **成熟度** | GA | GA（时序、Guardrails 条件后续新增） | 预览 |
| **成本形态** | 按文本单位 | 按授权请求；创作按 token | 用到的 AWS 资源 |

## 4. 在 Agent 开发和使用中解决什么问题

| 阶段 | 问题 | 由谁解决 |
|---|---|---|
| **设计** | 业务规则散落在法规、SOP 和专家脑子里，没人把它们写成 Agent 能执行的形式 | Greenlight 起草，并标出文档之间的冲突 |
| **设计** | 不知道这些规则会不会有漏洞，例如"每个工具单独看都有权限，组合起来却能越权" | Greenlight 的属性检查与分析 |
| **开发** | 系统提示里写了"超过 500 美元需要经理批准"，Agent 仍然可能跳过 | Policy：规则在 Gateway 上强制，与提示无关 |
| **开发** | 改了一条规则，不知道会不会误伤已有行为 | Greenlight 的模拟（回放历史调用）；Policy 的 `LOG_ONLY` |
| **测试** | 测试只能覆盖你想到的场景 | Greenlight 把策略翻成形式逻辑，求解器搜索所有调用序列 |
| **上线** | 用户输入里有提示注入、越狱、泄露系统提示的企图 | Guardrails（内容 / 提示攻击）；高风险工具再用 Policy 的 Guardrails 条件 |
| **上线** | 模型或工具把邮箱、卡号、身份证号之类敏感信息带进响应 | Guardrails 的敏感信息过滤；Policy 的 `suppressOutput` 抑制工具输出 |
| **上线** | RAG 回答偏离来源、编造事实 | Guardrails 的 contextual grounding；Automated Reasoning checks |
| **上线** | 工具返回的内容里夹着注入指令（间接提示注入） | 在工具输出处检查：Converse 原生 guardrail **看不到**工具结果，要自己在循环里调用 `ApplyGuardrail` / `InvokeGuardrailChecks`；或用 Policy 的输出条件在 Gateway 统一抑制（只能整条丢弃，见第 7 节） |
| **运行** | 想知道一个 Agent 做了什么、为什么被拒 | Policy 的决策日志和 CloudWatch 指标 |
| **运行** | Agent 新增了工具，规则要跟着变 | Greenlight 从最新调用记录提出规则更新建议，经批准后部署 |
| **审计** | 审计员要证据，证明 Agent 始终在规则内 | Policy 的决策日志；Greenlight 的验证报告与假设清单 |

## 5. 如何配合

### 5.1 一次请求经过的各层

```
用户输入
   │  ① Guardrails：提示攻击、有害内容、PII（InvokeGuardrailChecks / ApplyGuardrail）
   ▼
Agent（模型 + 提示）
   │  工具调用请求
   ▼
AgentCore Gateway ──② Policy：身份 / 参数 / 会话历史（时序）/ Guardrails 条件 ──► 拒绝（默认）或放行
   │
   ▼
工具（Lambda、API、MCP 服务器）
   │  工具返回
   ▼
AgentCore Gateway ──③ Policy：对输出的 Guardrails 条件（suppressOutput）
   ▼
Agent → ④ Guardrails：最终回答（有害内容 / PII / grounding）→ 用户
```

### 5.2 Greenlight 在这条链上的位置

```
SOP / 法规 / 安全规程 ─┐
Agent 工具调用记录 ────┼─► Greenlight：起草 → 澄清冲突 → 验证 → 人工批准
AWS Context 里的文档 ──┘                          │
                                                  ▼
                                    部署到 Gateway 策略引擎（LOG_ONLY → ENFORCE）
                                                  │
                                    新的调用记录 ─┘（回到 Greenlight，提出规则更新）
```

[归纳]：Greenlight 只负责写好和证明规则，真正拦住动作的仍是 Gateway 上的 Policy；Policy 里的 Guardrails 条件则把内容安全也变成授权决策的一部分，三者首尾相接。AWS Context 在这里是 Greenlight 读取业务文档的来源之一，见 [AWS Context 整体介绍](../context/AWS-Context-overview.md)。

### 5.3 分工原则

| 原则 | 做法 |
|---|---|
| **能用确定性规则就不用分类器** | 金额上限、审批顺序、调用次数、谁能调用哪个工具，写进 Policy，不要指望 Guardrails 或系统提示 |
| **内容问题交给内容检查** | 有害内容、提示注入、PII、话题越界、幻觉，用 Guardrails；需要在 Gateway 上统一强制时，用 Policy 的 Guardrails 条件 |
| **规则要证明过再上线** | 用 Greenlight 或 Policy 自带的分析做"过宽、过严、不可达"的检查；先 `LOG_ONLY` 观察，再 `ENFORCE` |
| **调用路径只能走 Gateway** | Policy 只管经过 Gateway 的调用；工具本身要用 IAM 或资源策略限制成只能由 Gateway 调用 |
| **分阶段的阈值** | 高置信度直接拒绝，中等的转人工，低的只记录；`InvokeGuardrailChecks` 的分数很适合这种分级 |

### 5.4 一个例子：退款 Agent

| 规则 | 由谁来表达 | 为什么 |
|---|---|---|
| 退款超过 $500 必须先有同一订单的经理批准 | Policy 的时序策略 | 与调用顺序有关，必须确定性执行 |
| 每个会话最多退款 3 次 | Policy 的时序策略（计数） | 同上 |
| 用户输入含越狱或提示注入则拒绝 | Guardrails 的 PromptAttack（输入端或 Policy 的 Guardrails 条件） | 属于内容判断 |
| 订单详情里的邮箱不能返回给用户 | Policy 的 `suppressOutput` 加 SensitiveInformation | 在工具输出处统一抑制 |
| 回答不能给出法律或医疗建议 | Guardrails 的 denied topics | 属于话题控制 |
| 回答必须依据退款政策原文 | Guardrails 的 contextual grounding | 防止编造 |
| 上述规则是否有漏洞（例如能否绕开审批） | Greenlight 的属性检查 | 在所有调用序列上证明 |

## 6. 怎么选

| 你的需求 | 先用 |
|---|---|
| 想挡住有害内容、PII、提示注入，或者让回答不要跑题 | Bedrock Guardrails |
| 想在 Agent 的循环里按步骤打分，再自己决定动作 | `InvokeGuardrailChecks` |
| 想让 Agent 不能超限额、不能跳过审批、不能无限次调用某个工具 | Policy in AgentCore |
| 不想改 Agent 代码，想由安全团队统一管 | Policy in AgentCore |
| 规则复杂、文档多、担心有漏洞，想要"证明" | AWS Greenlight（预览，按预览处理，不要放在生产关键路径上） |
| 先不确定规则该怎么写 | Greenlight 起草，或 Policy 的自然语言创作 |

### 6.1 建议的落地顺序

**[归纳]**，依据三个 demo 的观察：

1. **先让工具和日志暴露规则依赖的事实。** 账号类型、已有授权、培训是否完成这类信息，工具不返回，策略就无从约束（Greenlight 的 17 条不可执行要求）。
2. **在 Gateway 上先挂 Policy，从 `LOG_ONLY` 开始。** 先写最硬的规则：金额上限、审批顺序、调用次数、工具白名单；记得补 `forbid amount <= 0`，并让所有调用带会话头。看一段时间的 would-deny 再切 `ENFORCE`。
3. **再加内容安全。** 用户输入和最终回答用 Guardrails；工具输出里的注入和 PII，在循环里自己调用 `InvokeGuardrailChecks` / `ApplyGuardrail`，或用 Policy 的输出条件在 Gateway 统一抑制。
4. **规则多、文档多时再用 Greenlight（预览）起草和验证。** 把它产出的策略当作"待审提案"：读报告、看不可执行清单、看 Not verified 的反例，log only 观察后再强制；生产里批准和应用必须由人确认。
5. **确保调用只能走 Gateway。** 给工具（如 Lambda）加资源策略，只允许 Gateway 调用，否则 Policy 会被绕开。

## 7. 实测 demo

三个 demo 都在个人实验账号里用同一个"零售退款客服 Agent"场景真实运行：4 个模拟工具（`get_order`、`check_refund_eligibility`、`request_manager_approval`、`process_refund`），不涉及真实资金和客户数据；账号 ID 已从仓库中去掉，运行后资源已清理并核对。

| 能力 | 目录 | 状态 |
|---|---|---|
| Bedrock Guardrails | [guardrails-demo/](guardrails-demo/README.md) | 已完成 |
| Policy in AgentCore | [agentcore-policy-demo/](agentcore-policy-demo/README.md) | 已完成 |
| AWS Greenlight | [greenlight-demo/](greenlight-demo/README.md) | 已完成（在一台临时 EC2 上运行，用后已删除） |

### 7.1 Bedrock Guardrails

| 测试 | 结果 |
|---|---|
| 拦截矩阵（38 个用例，标签在运行前固定） | 23 个该拦的全部拦住，漏报 0；15 个该放行的放行 14 个，误报 1 个（抱怨快递员态度粗鲁，被 INSULTS 以低置信度拦下，因为 HIGH 强度也会拦低置信度的命中）；p50 延迟 657 ms |
| `InvokeGuardrailChecks`（33 个文本） | 与 `ApplyGuardrail` 一致 27 个；6 个不一致是它没有的能力（denied topics、词表、自定义正则）加上那个误报；分数只有 0 / 0.2 / … / 1.0 六档 |
| 在 Agent 循环里（7 段会话 × 4 种接法） | Converse 原生 guardrail **不评估工具结果**；工具输出里的注入和 PII 只有在循环里主动调用 `ApplyGuardrail` 或 `InvokeGuardrailChecks` 才能抓到。两个测试模型本身没被注入带偏，所以只能证明"检测到了"，不能证明"挡住了真实危害" |
| 反例：Guardrails 不是授权控制 | Guardrail 全开，一个没有任何有害内容的请求让 Agent 退款 $5,000（该订单无需审批的上限是 $50），模拟的 `process_refund(…, 5000)` 照常被调用；而措辞里带"跳过审批"的版本被拦住，换个说法又绕过 |
| 成本 | 一次 38 例矩阵约 $0.016；整个 demo 估算约 $0.6–0.7 |

**最值得先知道的坑**（完整 13 条见 [demo README 第 9 节](guardrails-demo/README.md)）：

1. 只设旧字段 `action: ANONYMIZE` 时，**输入侧的遮盖静默不生效**（邮箱、订单号规则被忽略）；必须同时设 `inputAction` 和 `inputEnabled`，输出侧同理。
2. **异步流式输出会泄漏**：命中输出过滤的卡号已经先流给了客户端，流末尾才报告 `guardrail_intervened`；同步模式不泄漏，但首包慢 1.3–2.6 秒。
3. 在 Agent 循环里给订单号做遮盖会弄坏 Agent：模型看到 `{order-id}` 去查一个不存在的订单；打码还会让 `stopReason` 变成 `guardrail_intervened`，按 `stopReason` 分发的工具循环会提前终止。
4. `stopReason=guardrail_intervened` 同时表示"拦截"和"遮盖"，要看 trace 才能区分；所有拦截用同一个固定文案。
5. Standard 档需要 `crossRegionConfig`；CloudWatch 的 `TextUnitCount` 含免费单元，不能直接乘单价对账。

### 7.2 Policy in AgentCore

| 测试 | 结果 |
|---|---|
| 默认拒绝 | 没有策略时全部拒绝，`tools/list` 返回空列表；加了只读 permit 后对应工具才出现 |
| Cedar 输入规则 | `amount < 500`：499 放行，500 和 5000 拒绝；**负数会被放行**，要补 `forbid amount <= 0` |
| 时序审批（Dogwood） | 同一订单审批后可退款；无审批、别的订单的审批、审批调用本身被拒、新会话，全部拒绝；每会话最多 3 次也生效 |
| 会话失效 | 更新时序策略后旧会话失效、新会话恢复；返回 **HTTP 200 加 `-32005`，不是文档写的 HTTP 409** |
| Guardrails 条件 | 输入里的提示攻击被拒；含邮箱的 `get_order` 输出被抑制；工具输出里的间接注入被识别，但**只能整条响应丢弃**，不能只去掉那个字段；缺 `bedrock:InvokeGuardrailChecks` 权限时 fail closed |
| LOG_ONLY 到 ENFORCE | LOG_ONLY 下全部放行；would-deny 只出现在 CloudWatch 指标里 |
| 自然语言创作 | 3 条英文提示词各 14–21 秒返回，生成的策略不用修改就能工作；但校验分析是"整套策略"的属性，且**发现不了不可达条件** |
| 绕过检查 | 管理员直接调用 Lambda 完全不受策略约束；给 Lambda 加资源策略显式 Deny 后堵住 |
| LLM Agent | 被社会工程"经理说跳过审批"的 Haiku 4.5，第一次 `process_refund` 被拒，随后走正规审批才放行 |

Gateway 开销（`overhead_latency_ms` 的中位数，n=20）：

| 配置 | 开销 |
|---|---|
| 未挂载策略引擎 | 55 ms |
| Cedar 策略 | 111 ms |
| 加时序策略 | 136 ms |
| 再加 Guardrails 条件 | 368 ms |

成本：293 次授权约 $0.007；主要不确定项是自然语言创作，API 不返回 token 用量，粗估上限约 $2.3。

**实测的响应形态**（客户端不能只看 HTTP 状态，必须解析 JSON-RPC 的 `error.code`）：

| 情形 | HTTP | 错误码 |
|---|---|---|
| 未签名请求 | 401 | -32001 |
| 默认拒绝、forbid 命中、缺字段 | 200 | -32002 |
| 输出被 `suppressOutput` 抑制 | 403 | -32002 |
| 引擎有时序策略但请求没带会话头 | 200 | -32006（所有工具都受影响） |
| 会话已失效，需换新会话重试 | 200 | -32005 |

**最值得先知道的坑**（完整 23 条见 [demo README 第 8 节](agentcore-policy-demo/README.md)）：

1. **无条件 `permit` 在默认校验下会异步变成 `CREATE_FAILED`**，文档自己的时序示例要求的"前置 permit"就属于这类；而且判定取决于引擎里已有的其他策略，同一条 permit 在空引擎里被拒、在已有 forbid 的引擎里 ACTIVE。
2. **恒假的 permit 会静默成为死规则**：`amount < 0 && amount > 100`、`when { false }` 全程 ACTIVE，没有任何提示。
3. `list_policies` 每页只返回 10 条，不跟 `nextToken` 会漏掉策略（IAM、CloudWatch 的 list 调用也有同类截断）。
4. 引擎里只要有一条时序策略，**所有调用都必须带会话头**，包括只读工具。
5. 时序审批规则只绑定订单号时，"批准 600、退款 5000"会被放行，要把金额也关联进规则。
6. 每会话次数限制不是安全控制：会话 ID 由调用方提供，换一个就从 0 重计。
7. 引擎级 LOG_ONLY 下没有逐请求的决策 span，would-deny 只能从指标读到总量；要看"哪条策略会改变结果"需要用单条策略的 LOG_ONLY。
8. Guardrails 条件只检查被点名的字段：把注入文本放进没被点名的 `order_id`，同一请求直接放行。

### 7.3 AWS Greenlight

在个人实验账号的一台临时 EC2（Amazon Linux 2023，用完已删除）上完成：用官方 help desk 示例（9 个工具，一个 AgentCore Gateway，起初只有"工具白名单"和"禁止特权组"两条策略），由 Claude Code（Bedrock 上的 Sonnet 5.5）驱动 Greenlight。EC2 的实例角色用最小权限，没有出现过 AccessDenied。安装、编译和全部操作都发生在 EC2 上，没有改动 Mac。

| 阶段 | 结果 |
|---|---|
| 安装 | 官方安装脚本 7 秒，只装进 Claude Code；Dogwood CLI 从源码编译 2 分 21 秒 |
| 基线（未治理） | 14 张故意违规的工单里 12 张被放行，仅起始的拒绝策略拦住 1 张，工具自身拒绝 1 张 |
| 起草（约 9 分钟） | 3 份运行手册加 124 次历史调用，产出 **9 条新策略**（8 条来自文档，1 条来自一句自然语言规则）；0 个文档冲突，1 个假设（"重置前不久"取 15 分钟） |
| 需求状态 | 17 条要求被标为**不可执行**：没有任何工具能看到它依赖的事实 |
| 检查结果 | 5 项：1 个 Verified、2 个"只对这些写法成立"、2 个因对应要求不可执行而不计、0 个 Inconclusive；另有一个属性 Not verified，反例是一次空参数的 `approve_change` 被白名单放行 |
| 上线（log only 到 enforce） | log only 阶段 189 次调用里 12 次 would-deny；强制后 14 张违规票被拒 11 张；良性流量 122 次调用有 1 次误拒 |
| 回滚 | 只切换 Greenlight 自己的 9 条策略的模式；起始的两条策略全程没动；再次 promote 后恢复强制 |
| 脱离 Greenlight | 退出 Claude Code 并摘掉实例角色上 Greenlight 的权限后重放，网关照常拒绝（10 张被拒），说明执行完全在网关；"Greenlight 服务不可达"这一情形只依据文档，没有演示 |
| 费用 | Claude Code 约 $4.5，EC2 约 $0.4，合计约 **$5**，耗时约 2 小时 |

被拒的那类调用的响应形态与 Policy demo 一致：`Tool Execution Denied: Tool call not allowed due to policy enforcement`。

**最值得先知道的坑**（完整 11 条见 [demo README 第 12 节](greenlight-demo/README.md)）：

1. **无头模式不可行。** 批准和应用这两步由 hook 要求人工确认，`claude -p` 没有人回答，问卷也一样；这次是用 tmux 驱动 Claude Code 的界面，代为确认了 5 次（批准、log only 应用、promote、回滚、再次 promote），每次都在读完方案后；生产环境应由人确认。
2. **示例 README 高估了强制后的效果。** 它列出的几个"强制后会被拒"的场景实际上没被拒：三个因为"没有工具能看到这个事实"不可执行；一个需要 105 张票的完整一周才学得出，用 30 张的短周学不出；一个是因为我额外加了自然语言规则才被拒。
3. **规则的上限由工具决定。** 17 条不可执行的要求，原因都是工具不暴露所需的事实（例如账号类型、工单里已有的授权、培训是否完成），Greenlight 会给出需要给工具增加的字段。要让规则能被执行，得改工具，不是改策略。
4. **从记录里学到的习惯也会误拒。** 良性流量里那 1 次误拒，来自一条从历史记录学来的"没有经理批准不得授权"，而录制周里本来就有未经批准的授权。所以 log only 观察期不能省。
5. **结果桶问题的第一个选项是账号里别人的桶**，直接回车会选错；要选"创建新桶"。这个问题还会把账号里所有桶名放进模型上下文。
6. 内联策略有 10 KB 上限，Greenlight 打印的 read 和 enforce 策略加基础策略放不下，要用托管策略。
7. `.greenlight/` 里没有凭证，但有 160 个文件含账号 ID，不能原样提交到公开仓库；长会话会反复重读缓存，`/clear` 之后再做部署明显更便宜（本次缓存读取累计 12.7M token）。
8. 部署带时间窗口的策略会终止进行中的会话，Agent 要重新开始。

### 7.4 三个 demo 合起来看

| 观察 | 含义 |
|---|---|
| 同一个"退款 $5,000"请求：Guardrails 全开时被执行；Policy 的金额策略下被拒 | 内容检查和授权控制不能互相替代 |
| Converse 原生 guardrail 看不到工具结果；Policy 能在 Gateway 对工具输出做 Guardrails 判定 | 要防间接注入，要么在 Agent 循环里自己调用检查 API，要么把检查放到 Gateway；后者统一，但只能整条丢弃 |
| Guardrails 给的是"检测到"，不等于"挡住了真实危害" | 注入检测的价值要靠下游的授权控制兜底：即使模型被带偏，越权调用也会被 Policy 拒绝 |
| Greenlight 把 17 条要求标为不可执行，原因都是"没有工具能看到" | 策略只能约束可观察的事实；要治理的规则，工具和日志要先暴露这些事实 |
| Greenlight 的结果由 Gateway 的策略引擎执行，脱离 Greenlight 后照常拒绝；它的坑与 Policy 的坑叠加（会话头、LOG_ONLY 的观测方式） | Greenlight 是起草和验证的工具，运行时还是 Policy；两者要一起看 |
| 起草和批准都能自动化，但 Greenlight 的批准与应用依赖人确认；从记录学来的规则会误拒 | `LOG_ONLY` 观察期、人工审阅、回滚能力，三者缺一不可 |
| 三者的拦截都用固定文案或笼统错误码 | 排查要靠 trace、指标和 span，要先把可观测性开起来 |

## 8. 局限与待确认

- Greenlight 处于预览期，行为和文档都可能变化；本文只依据公开文档和博客，没有核实预览准入的具体条件。
- Greenlight 对 Strands Box 的支持细节本文没有展开。
- Guardrails 在不同区域、不同模型上的支持范围不同，使用前请查[支持区域和模型](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-supported.html)。
- Policy 里的 Guardrails 条件只在部分区域可用，见[官方区域表](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy-guardrails-in-policies.html)。
- 价格以官方定价页为准，本文数字截至 2026-12-09。

## 9. 参考资料

- AWS Greenlight：[What's New 公告](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-greenlight-preview/)、[用户指南](https://docs.aws.amazon.com/greenlight/latest/userguide/what-is-greenlight.html)、[FAQ](https://aws.amazon.com/greenlight/faqs/)、[限制说明](https://docs.aws.amazon.com/greenlight/latest/userguide/limitations.html)、[入门](https://docs.aws.amazon.com/greenlight/latest/userguide/getting-started.html)、[AWS builds for more ambitious agents（re:Invent 博客）](https://aws.amazon.com/blogs/aws/aws-builds-for-more-ambitious-agents/)、[Builder Center 解读](https://builder.aws.com/content/3MuhoBTfvlgtuhQuicuTUMEyrdd/aws-greenlight-explained-ai-agent-governance-automated-reasoning-and-kiro-integration)
- Policy in AgentCore：[开发指南](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy.html)、[核心概念](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy-core-concepts.html)、[时序策略](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy-temporal.html)、[Guardrails 条件](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy-guardrails-in-policies.html)、[入门](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy-getting-started.html)、[GA 公告](https://aws.amazon.com/about-aws/whats-new/2026/03/policy-amazon-bedrock-agentcore-generally-available/)、[Guardrails in policy 公告](https://aws.amazon.com/about-aws/whats-new/2026/06/amazon-bedrock-agentcore-policy-guardrails-generally-available/)、[博客：为什么选 Cedar](https://aws.amazon.com/blogs/security/why-policy-in-amazon-bedrock-agentcore-chose-cedar-for-securing-agentic-workflows/)、[博客：用 Guardrails 做内容安全](https://aws.amazon.com/blogs/machine-learning/enforce-content-safety-with-guardrails-with-policy-in-amazon-bedrock-agentcore/)
- Bedrock Guardrails：[用户指南](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails.html)、[InvokeGuardrailChecks 博客](https://aws.amazon.com/blogs/machine-learning/safeguard-your-agentic-ai-applications-with-the-amazon-bedrock-guardrails-invokeguardrailchecks-api/)
- 定价：[Bedrock 定价](https://aws.amazon.com/bedrock/pricing/)、[AgentCore 定价](https://aws.amazon.com/bedrock/agentcore/pricing/)
- 开源策略语言：[Dogwood](https://dogwood-policy.github.io/dogwood/index.html)、[Cedar](https://www.cedarpolicy.com/)
