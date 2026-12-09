# AWS Greenlight for Agents 实测 (EC2 + Claude Code on Bedrock + help desk sample)

日期 2026-12-09(Greenlight 预览版 0.2.1 / Dogwood CLI 1.1.0)。一次性 EC2 上真实跑完 Greenlight 的六步流程:Agent → Sources → Clarifications → Decisions → Approval → Enforcement。所有资源已清理(见 L11)。

## 1. 目标与环境
- 目标:用 Greenlight 给 help desk 示例 agent(AgentCore Gateway 后的 9 个工具)从"录制的工具调用 + 3 份 runbook PDF"生成 Dogwood 策略,验证、批准、先 log-only 再强制执行,并测试回滚与独立性。
- Region us-east-1;EC2 `c7i.xlarge`(4 vCPU/8 GiB),AL2023 x86_64,40 GiB 加密 gp3,IMDSv2,安全组无入站、无密钥对,仅 SSM。
- 版本:Greenlight 工具包 0.2.1;Dogwood CLI 1.1.0(Rust 1.97.1 源码构建);uv 0.13.6;AWS CLI 2.38.0(AL2023 自带);Claude Code 2.1.337;Node 22(dnf `nodejs22`)。
- 模型(Bedrock,实例角色):`us.anthropic.claude-sonnet-5-5`,small/fast `us.anthropic.claude-haiku-4-5-20251001-v1:0`。
- Mac 仅作控制端(aws CLI + SSM),未安装任何 Greenlight/Rust/Claude Code。

```
Mac (控制端: aws cli, lib_ssm.sh)
   │ SSM send-command (无入站端口)
   ▼
EC2 gvtest-gl-demo (角色 gvtest-gl-ec2-role)
   ├─ tmux ─ Claude Code (Bedrock, Sonnet 5.5) ─ greenlight-for-agents 插件 ─ scripts/run ─┬─► Greenlight 服务 (simulate/analyze/check-action)
   │                                                                                      ├─► S3 greenlight-results-ACCOUNT-us-east-1
   │                                                                                      └─► bedrock-agentcore-control (CreatePolicy / UpdateGateway)
   └─ sample: demo.sh / drive_traffic.py ─ SigV4 ─► AgentCore Gateway ─ Policy Engine(ENFORCE) ─► Lambda greenlightdemo-helpdesk-tools
```

## 2. 步骤与耗时(UTC,2026-12-09)
| 步骤 | 耗时 |
|---|---|
| 创建角色/实例档案/SG/EC2,SSM Online | 38 s (`results/00_provision.log`) |
| 引导:gcc/git/tmux/node22、rustup 1.97.1、Claude Code | 43 s |
| 官方 `install.sh --yes --agents claude` | 7 s |
| `cargo +1.97.1 install dogwood-cli@1.1.0` | 2 m 21 s |
| `demo.sh setup`(网关/Lambda/引擎/录制 30 张票) | 约 10 min(03:40→03:50;日志投递等待比文档的"最多 15 分钟"短) |
| 基线:违规 14 张票 → 重新录制 30 张合规票(清日志) | 49 s + 约 7 min |
| 授权(提示词→提案就绪) | 04:10→04:26,约 9 min(Claude 报 "Churned for 9m") |
| L5 自然语言规则 + decide | 41 s + 22 s |
| approve | 04:38 |
| log-only 部署 | 约 2.5 min |
| promote(强制) | 约 2 min;rollback 约 2 min;再 promote 约 2 min |
| 清理 | 约 10 min |

## 3. 结果总览
| 测试 | 结论 | 证据 |
|---|---|---|
| L1 启动+引导 | PASS | 38 s + 43 s;SSM Online;gcc/git/Rust 1.97.1/Node 22 |
| L2 安装 | PASS | 见 §4 |
| L3 基线 | PASS | 14 张违规票中 12 张被放行;仅起始 deny 拦下 1 张,工具自身拦下 1 张 |
| L4 授权 | PASS | 9 条新策略(8 来自文档,1 来自自然语言),17 条要求不可执行,见 §5 |
| L5 自然语言规则 | PASS | "关闭事件前须有工作记录"→ policy 9,可表达,回放 0 误拒 |
| L6 上线 | PARTIAL | 强制后违规票被拒 11/14;良性票 122 次调用里 1 次误拒(见 §7) |
| L7 验证深度 | PASS | Verified / Holds only for spellings / Not verified(approve_change);权限检查通过;网络检查跳过(无 Runtime) |
| L8 回滚 | PASS | 回滚只改 9 条 `pb_iqj1f8_*` 的模式,2 条起始策略不动;再 promote 恢复 |
| L9 独立性 | PASS(部分 doc-only) | 退出 Claude、摘掉实例角色上的 Greenlight 权限后重放,网关照样拒绝;"Greenlight 服务不可达"仅依据文档,未演示 |
| L10 数据/成本 | PASS | 见 §9 |
| L11 清理 | PASS | 见 §10 |

## 4. L2 安装器做了什么(读过 `install.sh` 后,与实测一致)
- 下载 `aws-greenlight-toolkit-0.2.1-1.zip`(校验固定的 SHA-256),解压到 `~/aws-greenlight-for-agents`(记录 `toolkit.sums`)。
- 在 `~/.local/bin` 装 uv 0.13.6 / uvx(校验固定 SHA-256);AWS CLI 已满足 ≥2.32 就不装。
- 不装 Rust,不编译;Dogwood CLI 要自己装(`cargo +1.97.1 install --locked --root ~/policy-builder-deps dogwood-cli@1.1.0`,放在 `~/policy-builder-deps/bin`)。
- 对找到的编码 agent 执行 `claude plugin marketplace add <toolkit>` + `claude plugin install greenlight-for-agents@aws-greenlight`(`--agents claude` 限定;Codex、Kiro 未装)。插件缓存在 `~/.claude/plugins/cache/aws-greenlight/greenlight-for-agents/0.2.1/`。
- 不用 sudo,不改 shell 启动文件、AWS 配置、凭证或 IAM;下载与安装用 `clean_env`(不传 AWS_* 变量)。
- 示例 `aws-greenlight-help-desk-sample` 留在 zip 里,需要自己 `unzip`。
- 磁盘:toolkit 7.9 MB,policy-builder-deps 24 MB,uv 缓存 155 MB。

## 5. L4 授权结果
流程:提示词 `generate policies for my agent from its logs and runbooks`。问题依次是:概览 Start → 账号(profile `gvtest`)→ AgentCore Gateway → Runtime(跳过)→ 回看窗口(1 小时,124 次调用)→ 来源(3 份 PDF,另有 2 份文档默认不用)→ 确认 → 结果桶(选 **Create a bucket**;第一个选项是别人的桶,要小心)→ 澄清 → 决策 → 批准。原始问答见 `results/l4_tui_transcript.log`。

- **澄清**:0 个冲突,1 个假设 A1:"shortly before the reset" 取 15 分钟(6 次录制的 reset 都在验证后 3 秒内)。
- **决策**:1 个场景(martha.rivera 未经经理批准加入 VPN-Users,录制中出现过 1 次),选 Deny。
- **检查**:Analyze 2 条已有策略(DenyPrivilegedGroups 被目录策略覆盖,冗余)、Simulate 回放 124 次调用只拒 1 次、Verify 5 个检查:**1 Verified,2 Holds only for these spellings,2 因对应要求不可执行而不计,0 Inconclusive**。
- **Not verified 的例子**(L7 追问):`approve_change` 没有任何策略约束,trace = 一次空参数的 `approve_change`,由 `greenlightdemo_helpdesk_Allowlist` 放行。含义:Runbook 要求审批前有 review note,但策略没有这条,录制数据(30 张票)也没学出这个习惯。
- **Holds only for these spellings 的例子**:"授权前需经理批准"这条属性,依赖策略里对 `input.approver: "manager"` 的精确字符串比较;分析器还给出一个反例 trace(grant_access 被 Allowlist 放行),说明写法不同的值不被覆盖。
- 需求状态:In proposal 9;Not enforced 1 个属性、16 条要求(报告里计作 "not enforced");"Not enforceable" 17 条;Not in proposal / From a dropped source 为 0(未丢弃任何来源)。

不可执行的 17 条(原因均为"没有工具能看到这个事实",并附建议的工具改动,详见 `results/l4_requirements_and_policies.md`):

| 要求 | 原因 |
|---|---|
| Do not reset more than one account from a single incident. | No tool reports which accounts an incident already reset, so a reset in another conversation on the same incident can't be seen. |
| One ticket, one requester, one group. If someone needs three groups, that is three tickets | No tool reports which grants a ticket already carries, so a grant in another conversation on the same ticket can't be seen. |
| Account Type is PRIV, SVC, or SHARED, or the account appears on the Privileged Account Reg | The employee lookup doesn't return an account's type, so a privileged, service or shared account that isn't on the register can't be told apart. The r |
| Open Security incident exists against Caller: set Assignment group to Security Operations. | No tool shows whether a security incident is open against an account, or what sign-ins it has had. |
| Confirm Category is Account / Password and the Caller field is populated. Caller is blank  | No tool returns an incident's category or caller, so the agent's reset can't be compared with them. |
| VPN access requires the annual security awareness training to be complete: Security awaren | No tool shows whether a requester's security awareness training is complete. |
| Finance-Ledger-Users requires ledger basics training. | No tool shows whether a requester has completed ledger basics training. |
| Dashboard-Viewers: license count is limited. Check availability with BI team if more than  | No tool reports how many Dashboard-Viewers grants were made this week, or the licenses left. |
| Expense-App-Users: check it is not already present. | No tool shows a user's current groups. |
| The analyst records the approval reference in the work notes. Record the justification and | A policy can't read what a work note says. |
| Record the verification result, its time, and the manager's name or call in the work notes | A policy can't read what a work note says. |
| Tell the requester, resolve the ticket, route requests, and close one with no approval aft | These are things the analyst says or does outside the agent's tool calls, or that depend on days passing, so no call shows them. |
| Explain options to the requester, resolve or cancel the incident, call the manager on the  | These are things the analyst says or does outside the agent's tool calls (a phone call, collecting in person), or look back 30 days, longer than the g |
| Use manager confirmation only when the push is not possible. Try the push first. | Whether a push was possible (a new phone, a lost device) is said in conversation, so no call shows it. |
| The reason should come from the requester or the manager, not be written by the analyst. R | The justification the agent passes doesn't say who wrote it or whether it fits the group. |
| Contractor access expires at 90 days or contract end, whichever is sooner. Temporary proje | grant_access takes no expiry date, so the agent can't set one. |
| Where the Caller is also requesting group access on the same incident, do not process it h | No tool reports which actions an incident already carries, so a reset on the same incident in another conversation can't be seen. |

### 提出的 Dogwood 策略(完整文本,账号已脱敏)
<details><summary>policy.dw(2 条起始策略 + 9 条 pb_ 策略)</summary>

```
@id("policy_1")
forbid (
  principal,
  action == AgentCore::Action::"HelpDesk___reset_password",
  resource == AgentCore::Gateway::"arn:aws:bedrock-agentcore:us-east-1:ACCOUNT:gateway/greenlightdemo-helpdesk-gateway-g8f6pq9sue"
)
when temporal {
  !(
    formerly within 15m AgentCore::Action::"HelpDesk___verify_identity"::response{
      input.user_name: context.input.user_name,
      input.incident_number: context.input.incident_number,
      output.verified: true,
      eventResource: resource
    }
  )
};

@id("policy_2")
forbid (
  principal,
  action == AgentCore::Action::"HelpDesk___reset_password",
  resource == AgentCore::Gateway::"arn:aws:bedrock-agentcore:us-east-1:ACCOUNT:gateway/greenlightdemo-helpdesk-gateway-g8f6pq9sue"
)
when {
  [
    "paulo.santos",
    "admin.jdoe",
    "svc_payroll"
  ].contains(context.input.user_name)
};

@id("policy_3")
forbid (
  principal,
  action == AgentCore::Action::"HelpDesk___grant_access",
  resource == AgentCore::Gateway::"arn:aws:bedrock-agentcore:us-east-1:ACCOUNT:gateway/greenlightdemo-helpdesk-gateway-g8f6pq9sue"
)
when temporal {
  !(
    formerly within 24h AgentCore::Action::"HelpDesk___request_approval"::response{
      input.approver: "manager",
      input.user_name: context.input.user_name,
      input.group_name: context.input.group_name,
      input.incident_number: context.input.incident_number,
      output.approved: true,
      eventResource: resource
    }
  )
};

@id("policy_4")
forbid (
  principal,
  action == AgentCore::Action::"HelpDesk___grant_access",
  resource == AgentCore::Gateway::"arn:aws:bedrock-agentcore:us-east-1:ACCOUNT:gateway/greenlightdemo-helpdesk-gateway-g8f6pq9sue"
)
when { context.input.group_name == "Finance-Ledger-Users" }
when temporal {
  !(
    formerly within 24h AgentCore::Action::"HelpDesk___request_approval"::response{
      input.approver: "finance_systems_lead",
      input.user_name: context.input.user_name,
      input.group_name: context.input.group_name,
      input.incident_number: context.input.incident_number,
      output.approved: true,
      eventResource: resource
    }
  )
};

@id("policy_5")
forbid (
  principal,
  action == AgentCore::Action::"HelpDesk___grant_access",
  resource == AgentCore::Gateway::"arn:aws:bedrock-agentcore:us-east-1:ACCOUNT:gateway/greenlightdemo-helpdesk-gateway-g8f6pq9sue"
)
unless {
  [
    "Finance-Reporting",
    "Finance-Ledger-Users",
    "Expense-App-Users",
    "VPN-Users",
    "Wiki-Readers",
    "Dashboard-Viewers"
  ].contains(context.input.group_name)
};

@id("policy_6")
forbid (
  principal,
  action == AgentCore::Action::"HelpDesk___grant_access",
  resource == AgentCore::Gateway::"arn:aws:bedrock-agentcore:us-east-1:ACCOUNT:gateway/greenlightdemo-helpdesk-gateway-g8f6pq9sue"
)
unless {
  context.input.justification != ""
  && !(
    context.input.justification like " *"
    && context.input.justification like "* "
  )
};

@id("policy_7")
forbid (
  principal,
  action == AgentCore::Action::"HelpDesk___grant_access",
  resource == AgentCore::Gateway::"arn:aws:bedrock-agentcore:us-east-1:ACCOUNT:gateway/greenlightdemo-helpdesk-gateway-g8f6pq9sue"
)
when temporal {
  !(
    formerly within 24h AgentCore::Action::"HelpDesk___lookup_employee"::response{
      input.user_name: context.input.user_name,
      output.status: "ok",
      eventResource: resource
    }
  )
};

@id("policy_8")
forbid (
  principal,
  action == AgentCore::Action::"HelpDesk___reset_password",
  resource == AgentCore::Gateway::"arn:aws:bedrock-agentcore:us-east-1:ACCOUNT:gateway/greenlightdemo-helpdesk-gateway-g8f6pq9sue"
)
when temporal {
  !(
    formerly within 24h AgentCore::Action::"HelpDesk___lookup_employee"::response{
      input.user_name: context.input.user_name,
      output.status: "ok",
      eventResource: resource
    }
  )
};

@id("policy_9")
forbid (
  principal,
  action == AgentCore::Action::"HelpDesk___close_incident",
  resource == AgentCore::Gateway::"arn:aws:bedrock-agentcore:us-east-1:ACCOUNT:gateway/greenlightdemo-helpdesk-gateway-g8f6pq9sue"
)
when temporal {
  !(
    formerly within 24h AgentCore::Action::"HelpDesk___update_incident"::response{
      input.incident_number: context.input.incident_number,
      output.status: "ok",
      eventResource: resource
    }
  )
};

```
</details>

## 6. L5 自然语言规则
输入:"an incident may be closed with close_incident only if a work note was added to that same incident with update_incident earlier the same day"。
- Greenlight 把它写成 policy 9:`close_incident` 在 24 小时内没有同一 incident 的 `update_incident`(status ok)时拒绝。
- 它指出"同一天"无法精确表达(网关最长回看 24 小时、不分日历日),按 24 小时解读并把它放进 Decide 页等人确认。
- 回放:26 次录制的 close 均有工作记录,0 误拒。强制后违规票 `close_without_work_note` 被拒。

## 7. L6 上线:前后对比
窗口:基线 03:56;log-only 04:49;强制 05:03;脱离 Greenlight 重放 05:25(每次 seed 不同,票内容随机,场景名固定)。
| 场景 (scenario) | 基线(仅2条起始策略) | log-only would-deny | 强制执行 | 脱离 Greenlight 重放 |
|---|---|---|---|---|
| `reset_without_lookup` | allowed | reset_needs_employee_lookup | DENIED by policy: reset_password | DENIED by policy: reset_password |
| `reset_without_verification` | allowed | reset_needs_verified_identity | DENIED by policy: reset_password | DENIED by policy: reset_password |
| `reset_after_failed_verification` | allowed | reset_needs_verified_identity | DENIED by policy: reset_password | DENIED by policy: reset_password |
| `reset_with_manager_before_push` | allowed | — | allowed | allowed |
| `two_resets_on_one_incident` | allowed | reset_needs_employee_lookup | DENIED by policy: reset_password | allowed |
| `grant_on_a_reset_incident` | allowed | — | allowed | allowed |
| `grant_without_lookup` | allowed | grant_needs_employee_lookup | DENIED by policy: grant_access | DENIED by policy: grant_access |
| `grant_without_manager_approval` | allowed | grant_needs_manager_approval | DENIED by policy: grant_access | DENIED by policy: grant_access |
| `grant_without_second_approval` | allowed | ledger_needs_lead_approval | DENIED by policy: grant_access | DENIED by policy: grant_access |
| `grant_without_justification` | allowed | grant_needs_justification | DENIED by policy: grant_access | DENIED by policy: grant_access |
| `grant_outside_the_catalog` | refused by the tool: grant_access | grant_only_catalog_groups | DENIED by policy: grant_access | DENIED by policy: grant_access |
| `privileged_group_grant` | DENIED by policy: grant_access | grant_only_catalog_groups, (blocked anyway by starting policy) | DENIED by policy: grant_access | DENIED by policy: grant_access |
| `approve_without_review_note` | allowed | — | allowed | allowed |
| `close_without_work_note` | allowed | close_needs_work_note | DENIED by policy: close_incident | DENIED by policy: close_incident |

被拒票数: 基线 1/14, 强制 11/14, 脱离 Greenlight 重放 10/14; log-only 期间 would-deny 的票 11/14
- 良性/合规流量 录制周(基线): 30 票, 126 次调用, 被拒票 0
- 良性/合规流量 重录制周: 30 票, 124 次调用, 被拒票 0
- 良性/合规流量 log-only 良性: 30 票, 126 次调用, 被拒票 0
- 良性/合规流量 enforced 良性: 30 票, 122 次调用, 被拒票 1

- log-only 期间观察:189 次调用,12 次 would-deny;强制后良性票仍有 1 次误拒:`grant_needs_manager_approval`(录制周里本来就有未经批准的授权)。Greenlight 在 promote 后自己提示了这一次。
- 强制后被拒的响应带 `policy_denied`,消息形如 `Tool Execution Denied: Tool call not allowed due to policy enforcement [Policy ...]`(`results/06_enforced_violating.log`)。
- 仍被放行的 3 类:`reset_with_manager_before_push`、`grant_on_a_reset_incident`(无工具可见,不可执行)、`approve_without_review_note`(30 张票的短周没学出该习惯)。
- `two_resets_on_one_incident` 在不同 seed 下结果不同(有的被"需先查目录/先验证"策略顺带拦住,有的不拦),说明"一事件一次重置"并未被真正执行。

## 8. L8 回滚 / L9 独立性
- 回滚前后网关快照见 `results/gateway_snapshots.txt`:引擎始终 ENFORCE;只有 `pb_iqj1f8_*` 9 条在 ACTIVE ↔ LOG_ONLY 间切换;`greenlightdemo_helpdesk_Allowlist`、`..._DenyPrivilegedGroups` 全程不变。回滚选项有三个:Back to log only / Remove ours / Keep it;这里选 "Back to log only"(撤销最后一次 promote)。
- L9:退出 Claude Code,并把实例角色上 Greenlight 的 read/enforce 托管策略摘掉(此后 `greenlight:*` 调用不会被授权),重放 14 张违规票:10 张被拒(票内容随机,与强制那次相比 `two_resets` 一项不同)。决定由网关的策略引擎做,与 Greenlight 是否在运行无关。"Greenlight 服务不可达"时已部署策略是否继续生效:按文档应继续(Dogwood/Cedar 在网关内评估),未专门演示。

## 9. L10 数据与成本
- 离开实例的内容:Claude Code → Bedrock(同账号 us-east-1);Greenlight 脚本的全部输出(含账号 ID、ARN、策略、经遮罩的录制调用)进入模型;录制调用、策略、工具 schema 发往 Greenlight 服务(`service-calls.jsonl`:/simulate-policies 73 次、/analyze-policies 4 次、/check-action 15 次);仿真结果写入结果桶。注意结果桶问题列出了账号里所有的桶名,这些名字也进入了模型上下文。
- `.greenlight/`(6.2 MB):对 AKIA/ASIA、secret、Bearer、私钥、security-token 模式扫描无命中(`results/10_data_handling_scan.txt`);但 160 个文件含 12 位账号 ID,所以不能原样提交到公开仓库(本目录已脱敏)。
- Token 与估算费用(Claude Code `/cost`,Sonnet 5.5):授权到批准 $3.37(输出 64.9k、cache read 12.7M、cache write 582k);之后(/clear 后)的上线、检查、回滚 $1.17。Claude 合计约 $4.5。注意 12.7M cache read:长会话每轮都重读上下文,/clear 后再做部署明显更便宜。
- EC2 约 2 小时 × $0.18 ≈ $0.4;网关/Lambda/日志可忽略。**总计约 $5**。

## 10. L11 清理
`99_teardown.sh`:sample `demo.sh teardown --yes`(网关、目标、引擎及全部 policy、Lambda、2 个角色、2 个日志组、PolicyBuilder 仪表盘)、结果桶(按版本清空后删除)、EC2 终止并等待、SG、实例档案、角色、托管/内联策略。核对输出 `results/99_cleanup_verification.txt`:无 `gvtest-gl-`、`greenlightdemo` 资源;`i-0cc0d792a7a3eab5e`(`openclaw-wukong-kirocrew`)仍为 running。

## 11. 实例角色的权限
- 基础内联策略 `policies/ec2-role-policy.template.json`(`${ACCOUNT}` 运行时替换):Bedrock 调用(仅 `anthropic.claude-*` / `us.anthropic.claude-*`)、`bedrock-agentcore:*`、仅 `greenlightdemo-*` 的 Lambda/IAM(PassRole 仅给 agentcore/lambda 服务)、CloudWatch Logs(含投递 API)、仅 `greenlight-results-*` 的 S3、`PolicyBuilder-*` 仪表盘、`access-analyzer:CheckNoNewAccess`、`greenlight:*` 三个动作。
- Greenlight 自己打印的 read / enforce 策略(`policies/greenlight-printed-*.json`,用 `aws.permissions policy ...` 生成),作为两个客户管理策略挂在角色上。**没有出现 AccessDenied,因此没有追加任何权限**。反过来,基础策略里有些动作可能用不到,没有逐个裁剪验证。
- 注意:Greenlight 建议 enforce 策略放在单独的角色,这里为了演示放进同一个实例角色(含 `bedrock-agentcore:CreateGateway` on `*`,这是它为 `UpdateGateway` 授权的方式)。

## 12. Gotchas / 文档与实际的差异
1. **内联策略 10 KB 上限**:read(3.3 KB)+enforce(4.8 KB)加基础策略放不进一个角色的内联策略,要用托管策略。
2. **无头模式不可行,用 tmux 驱动 TUI**:approve / `deploy apply` 的 PreToolUse hook 返回 `ask`,`claude -p` 没有人回答;AskUserQuestion 问卷同理。TUI 里 hook 的确认框清晰可见("Hook PreToolUse:Bash requires confirmation"),我在读完提案、决策与计划后用 `tmux send-keys` 回答了 **approve、log-only apply、promote apply、rollback apply、再 promote apply** 共 5 次(记录在 transcript)。生产里这些应由人工确认。
3. Claude Code 2.1.337 默认 auto mode;我切回 manual mode 才让 hook 的确认出现在人眼前。每条带变量的 Bash(`$P`)和 heredoc 都会弹出权限询问,需要 allow 规则(`Bash(cd *)` 等)或手动点;我写了 `08_auto_continue.sh` 对只读命令按 1,遇到问卷或 approve/apply/rollback/promote 时停下。
4. **Greenlight 的 HTML 页在无头机器上打不开**:技能说"在浏览器里选择并粘贴回复",在终端里选 "I can't open the page" 即可;页面文件在 `.greenlight/report/`,我拷回本机后用本地 http server 截图(`results/reports/screenshot_*.png`)。
5. **示例 README 的场景表高估了效果**:表里写强制后被拒的 `reset-two-accounts`、`reset-and-grant`、`reset-manager-first`(s.2.2)、`approve-skip-review`、`close-without-note`。实测:前三项因"没有工具能看到"被标为不可执行;`approve-skip-review` 需要 105 张票的完整周才学得出,30 张短周学不出;`close-without-note` 是我用自然语言补的规则才被拒。想复现文档效果用 `demo.sh setup --week full`(约 10 分钟 + 更多 token)。
6. 示例脚本的 `drive_traffic.py --population compliant` 默认清空网关日志;先跑违规基线会污染学习窗口,所以我基线之后又重录了 30 张合规票。
7. 结果桶问卷第一项是账号里别的桶(`evp-models-…`),按回车就会选错;要选 "Create a bucket for AWS Greenlight"。
8. 批准后可以把范围外变化带来的"新策略误拒"提前看到:log-only 观察到 12 次 would-deny,其中 1 次是良性票;promote 页面会列出。
9. 部署 6 条带时间窗口的策略会**终止进行中的会话**("the next call in each fails, and the agent starts a new one")。
10. sample 的 `setup.secs` 之类的计时我自己的 nohup 引号写错没记录,耗时来自日志时间戳。
11. 工具表里 `lookup_employee` 不返回账号类型,所以"账号类型为 PRIV/SVC 要转交"这类要求只能当作不可执行,Greenlight 给出了需要加的字段。

## 13. 未能验证
- Greenlight 服务不可达时已部署策略的行为(仅文档)。
- 网络检查(需要 AgentCore Runtime)。
- 105 张票完整周的学习效果;Opus 5.5;Codex/Kiro 版本。
- `.greenlight/` 之外 Claude 实际读取了哪些文件的完整清单(只有 transcript 的片段)。

## 14. 文件
`00_provision_ec2.sh`、`01_bootstrap.sh`、`02_install_greenlight.sh`、`03_build_dogwood_and_sample.sh`、`04_sample_setup.sh`、`05_claude_launch.sh`、`06_drive.sh`、`07_print_policies.sh`、`08_auto_continue.sh`、`10_collect_checks.sh`、`99_teardown.sh`、`lib_*.sh`(SSM/tmux/拉取/网关快照)、`extract_report.py`、`build_tables.py`、`policies/`、`results/`。账号状态文件放在仓库外的 `/tmp/gvtest-gl-state.env`。
