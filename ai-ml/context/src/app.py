"""AgentCore Runtime 入口：退货 Agent（规则引擎 + Bedrock KB 条款检索）
本地:  python app.py   然后 curl localhost:8080/invocations
部署:  见 README.md
"""
import os
from bedrock_agentcore.runtime import BedrockAgentCoreApp
from strands import Agent

import return_agent_strands_kb as ra

app = BedrockAgentCoreApp()
_agents = {}  # session_id -> Agent（同一会话复用，保留多轮上下文）


def resolve_user(payload: dict, context) -> str:
    """生产环境：开启 Runtime 的 JWT inbound auth，从已验证的 token claims 取 email。
    Demo：允许从 payload['user'] 传入（仅测试用，生产务必移除）。"""
    if os.getenv("ALLOW_PAYLOAD_USER", "true") == "true" and payload.get("user"):
        return payload["user"]
    return os.getenv("DEMO_USER", "alice@example.com")


def get_agent(session_id: str) -> Agent:
    if session_id not in _agents:
        tools = ra.base_tools + [ra.search_policy]
        _agents[session_id] = Agent(model=ra.model, system_prompt=ra.SYSTEM_PROMPT, tools=tools)
    return _agents[session_id]


@app.entrypoint
def invoke(payload: dict, context):
    prompt = payload.get("prompt", "").strip()
    if not prompt:
        return {"error": "缺少 prompt"}
    # Runtime 每个会话独立 microVM，按请求设置当前用户即可
    ra.CURRENT_USER = resolve_user(payload, context)
    session_id = getattr(context, "session_id", None) or "local"
    result = get_agent(session_id)(prompt)
    return {"user": ra.CURRENT_USER, "session_id": session_id, "answer": str(result)}


if __name__ == "__main__":
    app.run()
