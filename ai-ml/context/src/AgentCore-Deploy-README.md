# 退货 Agent → AgentCore Runtime 部署

## 目录
```
return_agent_runtime/
├── app.py                        # Runtime 入口（BedrockAgentCoreApp）
├── return_agent_strands_kb.py    # Agent 工具 + KB 检索（metadata filter）
├── return_ontology_demo.py       # 本体规则引擎 + 样例订单
├── requirements.txt
└── kb_model_policy.json          # 需追加到执行角色的权限
```

## 1. 本地验证
```bash
pip install -r requirements.txt
export AWS_REGION=us-east-1 KB_ID=<KB_ID> POLICY_VERSION=2026
python app.py
# 另一个终端
curl -s localhost:8080/invocations -H 'Content-Type: application/json' \
  -d '{"prompt":"上周买的跑鞋挤脚，能退吗？","user":"alice@example.com"}'
```

## 2. 部署（AgentCore starter toolkit）
```bash
pip install bedrock-agentcore-starter-toolkit
agentcore configure -e app.py -r us-east-1      # 交互式：执行角色/ECR 自动创建即可
agentcore launch \
  --env KB_ID=<KB_ID> --env POLICY_VERSION=2026 \
  --env MODEL_ID=us.anthropic.claude-sonnet-4-5-20250929-v1:0
```
部署后给执行角色追加 `kb_model_policy.json` 中的权限（替换占位符）：
```bash
aws iam put-role-policy --role-name <AgentCoreExecutionRole> \
  --policy-name ReturnAgentKB --policy-document file://kb_model_policy.json
```

## 3. 调用测试（同一 session 多轮）
```bash
SID=$(uuidgen)-$(uuidgen | cut -c1-8)        # session id 需 ≥33 字符
agentcore invoke '{"prompt":"上周买的跑鞋挤脚，能退吗？","user":"alice@example.com"}' --session-id $SID
agentcore invoke '{"prompt":"没穿过，吊牌都在"}' --session-id $SID
agentcore invoke '{"prompt":"好的，帮我申请退货"}' --session-id $SID
# 越权测试
agentcore invoke '{"prompt":"订单 O88123 能退吗","user":"bob@example.com"}'
```
预期：第 2 轮返回"可退，2027-01-15 前"并引用 §3.2 原文；越权测试被 ACL 拒绝。

## 4. 上生产前必改
| 项 | Demo | 生产 |
|---|---|---|
| 用户身份 | payload['user'] | Runtime 开 JWT inbound auth（Cognito/IdP），从 claims 取；设 `ALLOW_PAYLOAD_USER=false` |
| 订单数据 | 内存字典 | 订单库 / AWS Context MCP |
| 会话记忆 | 进程内 dict | AgentCore Memory |
| 可观测性 | — | 开启 CloudWatch Transaction Search，查看 Strands traces |
| 退款动作 | 返回假单号 | 经 AgentCore Gateway 调 OMS，加人工审批 |
