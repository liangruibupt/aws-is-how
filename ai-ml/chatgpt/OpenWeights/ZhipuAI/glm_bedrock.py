"""
Z.ai GLM 5.x on Amazon Bedrock via the OpenAI-compatible APIs.

GLM 5.4 is Z.ai's first Loop Transformer model: it runs the 28 layers of the
GLM-5 base model twice, so it reasons more deeply at 750B parameters. Z.ai
positions it for coding beyond software: games, videos, 3D and mechanical
models. This file covers GLM 5.4 (default), GLM 5.3 and GLM 5 with one switch:
BEDROCK_GLM_MODEL_ID.

Model cards (AWS):
  https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-zai-glm-5-4.html
  https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-zai-glm-5-3.html
  https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-zai-glm-5.html
Announcement (GLM 5.4 GA, 2026-12-04):
  https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-bedrock-glm-5-4/

KEY FACTS (verified against the model cards):
  | Model   | Model IDs                                  | Context / max out | reasoning_effort                          |
  | GLM 5.4 | us.zai.glm-5.4, global.zai.glm-5.4 (CRIS)  | 1M / 128K         | low | high | highest (default highest)  |
  | GLM 5.3 | us.zai.glm-5.3, global.zai.glm-5.3 (CRIS)  | 1M / 128K         | low|medium|high|xhigh|max (default max) |
  | GLM 5   | zai.glm-5 (in-Region; runtime or mantle)   | 200K / 128K       | not configurable                          |
  * GLM 5.4 / 5.3: cross-Region inference ONLY; the bare id is not usable.
    Access is limited to ELIGIBLE customers (contact your AWS account team).
    Without it, every API returns "400 The provided model identifier is
    invalid", even though list-inference-profiles shows the profile.
  * Reasoning is always on for 5.4 and 5.3: "none"/"minimal" fail validation,
    and 5.3's medium/xhigh/max are rejected by 5.4 (and vice versa for
    "highest"). Reasoning shares the output budget, so keep the limit large.
  * GLM 5.4 endpoint: bedrock-runtime only (not bedrock-mantle).
    base_url = https://bedrock-runtime.{region}.amazonaws.com/openai/v1
    APIs: Chat Completions (card sample), Responses, Converse, InvokeModel.
  * GLM 5.4 input/output: TEXT only (no image input).
  * Supported: streaming, implicit + explicit prompt caching (Responses and
    Chat Completions; min 1,024 tokens per checkpoint, TTL >= 30 min),
    Guardrails, structured outputs, client-side tool calling, reasoning
    effort, application inference profiles, Standard/Priority/Flex tiers.
    NOT supported: server-side tools (so no Web Search), Knowledge Bases,
    intelligent prompt routing, Count tokens, abuse detection, watermarking.
  * Pricing per 1M tokens, Standard tier, GLM 5.4 — Global CRIS: $1.40 in /
    $4.40 out, $0.26 cache read, $1.75 cache write (30 min). US CRIS: $1.54 /
    $4.84 / $0.286 / $1.925.
  * Quota burndown: 1 output token consumes 10 quota tokens.
  * US profile routes among US Regions only; Global may run inference in any
    supported commercial Region worldwide.
  * GLM 5 (verified 2026-12-05 on bedrock-runtime): Chat Completions, tool
    calling and Converse work; the Responses API returns "400 ... does not
    support the '/openai/v1/responses' API" (so `responses`/`structured` are
    5.4/5.3 only), and explicit prompt caching reports no cached tokens.
  * Verified 2026-12-05 in two internal accounts: GLM 5.4 returned "identifier
    is invalid" (not entitled) and GLM 5.3 returned 429 because its CRIS TPM
    quotas were 0 (AWS default 10M). Run `check` first.

Auth: Bedrock API key as OPENAI_API_KEY (or AWS_BEARER_TOKEN_BEDROCK), else a
short-term token from aws-bedrock-token-generator via your AWS credentials.
    export AWS_REGION="us-west-2"
    export BEDROCK_GLM_MODEL_ID="global.zai.glm-5.4"   # or global.zai.glm-5.3 / zai.glm-5
    export GLM_REASONING_EFFORT="high"                 # must be valid for the model

Usage:
  python glm_bedrock.py check              # which GLM 5.x ids this account can call
  python glm_bedrock.py                    # basic Chat Completions
  python glm_bedrock.py stream             # streaming
  python glm_bedrock.py tools              # client-side function-calling loop
  python glm_bedrock.py responses          # Responses API
  python glm_bedrock.py structured         # structured output (JSON schema)
  python glm_bedrock.py effort             # same coding task at each effort level
  python glm_bedrock.py cache              # explicit prompt cache write + hit
  python glm_bedrock.py converse           # boto3 Converse
  python glm_bedrock.py build video        # Transformer explainer HTML (same prompt as Ergo)
  python glm_bedrock.py build video pelican  # 10 s pelican-on-a-bicycle clip (same prompt as Kimi)
  python glm_bedrock.py build fps          # first-person shooter web game HTML
  python glm_bedrock.py "your question"    # basic, custom prompt
Record a generated video page to mp4 with ../Amazon/record_video.py (needs window.explainer).
Set GLM_BUILD_OUT to choose the output file.

Prereqs: pip install -U openai boto3 aws-bedrock-token-generator
"""

import argparse
import json
import os
import re
import sys
import time

from openai import OpenAI

REGION = os.getenv("AWS_REGION", "us-west-2")
MODEL_ID = os.getenv("BEDROCK_GLM_MODEL_ID", "global.zai.glm-5.4")
BASE_URL = os.getenv(
    "OPENAI_BASE_URL", f"https://bedrock-runtime.{REGION}.amazonaws.com/openai/v1"
)
MAX_OUTPUT = int(os.getenv("GLM_MAX_OUTPUT_TOKENS", "16384"))
HERE = os.path.dirname(os.path.abspath(__file__))

# Valid reasoning_effort values per model family, from the model cards.
EFFORTS = {
    "glm-5.4": ("low", "high", "highest"),
    "glm-5.3": ("low", "medium", "high", "xhigh", "max"),
}
PRICES = {  # per 1M tokens, Standard tier, GLM 5.4
    "global": {"input": 1.40, "output": 4.40},
    "us": {"input": 1.54, "output": 4.84},
}


def _family(model_id: str) -> str:
    match = re.search(r"glm-5(?:\.\d)?", model_id)
    return match.group(0) if match else model_id


def _efforts(model_id: str = MODEL_ID) -> tuple[str, ...]:
    return EFFORTS.get(_family(model_id), ())


def _default_effort() -> str | None:
    allowed = _efforts()
    if not allowed:
        return None  # GLM 5: no effort parameter
    wanted = os.getenv("GLM_REASONING_EFFORT", "high")
    if wanted not in allowed:
        sys.exit(f"GLM_REASONING_EFFORT={wanted!r} is not valid for {MODEL_ID}; "
                 f"choose one of {', '.join(allowed)}")
    return wanted


EFFORT = _default_effort()


def _effort_kw(effort: str | None = EFFORT) -> dict:
    return {"reasoning_effort": effort} if effort else {}


def _api_key() -> str:
    key = os.getenv("OPENAI_API_KEY") or os.getenv("AWS_BEARER_TOKEN_BEDROCK")
    if key:
        return key
    from aws_bedrock_token_generator import provide_token

    return provide_token(region=REGION)


client = OpenAI(base_url=BASE_URL, api_key=_api_key(), timeout=1800)

DEFAULT_PROMPT = (
    "Design a distributed architecture on AWS in Python that should support "
    "100k requests per second across multiple geographic regions"
)
STREAM_PROMPT = """
    During our team meetings, team members rarely raise questions or engage in active Q&A sessions.
    Even when I pause and ask everyone if they have any questions, there is little response.
    In contrast, members of other teams discuss extensively and ask me numerous questions when faced with the same topics.
    What are the underlying reasons for this, and how can I improve the situation?
    Please provide a detailed analysis and actionable recommendations.
"""
WEATHER_PARAMETERS = {
    "type": "object",
    "properties": {
        "location": {"type": "string", "description": "City name, e.g. Tokyo"},
        "unit": {"type": "string", "enum": ["celsius", "fahrenheit"]},
    },
    "required": ["location"],
    "additionalProperties": False,
}
WEATHER_QUESTION = "What's the weather in Tokyo and in Paris? Compare them in one sentence."
CODING_TASK = (
    "Write a Python function `merge_intervals(intervals: list[tuple[int, int]]) -> "
    "list[tuple[int, int]]` that merges overlapping closed intervals. Handle empty "
    "input and unsorted input. Return only the code with a docstring and three "
    "doctest examples."
)


def get_weather(location: str, unit: str = "celsius") -> dict:
    fake = {"Tokyo": {"temp": 22, "condition": "clear"},
            "Paris": {"temp": 14, "condition": "rainy"}}
    return {"location": location, "unit": unit,
            **fake.get(location, {"temp": 20, "condition": "unknown"})}


def _reasoning_tokens(usage: object) -> int:
    details = getattr(usage, "completion_tokens_details", None) or getattr(
        usage, "output_tokens_details", None)
    return getattr(details, "reasoning_tokens", 0) or 0


# ===========================================================================
# Access check
# ===========================================================================

def check_access() -> None:
    """Call every GLM 5.x id once and report which ones this account can use."""
    ids = [("global.zai.glm-5.4", "low"), ("us.zai.glm-5.4", "low"),
           ("global.zai.glm-5.3", "low"), ("us.zai.glm-5.3", "low"),
           ("zai.glm-5", None)]
    for model_id, effort in ids:
        start = time.time()
        try:
            r = client.chat.completions.create(
                model=model_id, messages=[{"role": "user", "content": "Reply with: OK"}],
                max_tokens=2048, **_effort_kw(effort))
            print(f"[Check] {model_id:20} OK   {time.time() - start:5.1f}s "
                  f"{r.choices[0].message.content!r}")
        except Exception as e:  # noqa: BLE001 - report every failure shape
            msg = str(e)
            hint = (" -> no access (eligible customers only)" if "identifier is invalid" in msg
                    else " -> quota is 0 or throttled" if "429" in msg else "")
            print(f"[Check] {model_id:20} FAIL {time.time() - start:5.1f}s {msg[:90]}{hint}")


# ===========================================================================
# Chat Completions API — the API the GLM 5.4 card's sample code uses
# ===========================================================================

def chat_example(prompt: str = DEFAULT_PROMPT) -> str:
    response = client.chat.completions.create(
        model=MODEL_ID,
        messages=[{"role": "system", "content": "You are a concise assistant."},
                  {"role": "user", "content": prompt}],
        max_tokens=MAX_OUTPUT,
        **_effort_kw(),
        # service_tier="flex",  # optional: "priority" | "flex"
    )
    text = response.choices[0].message.content
    print("[Chat]", text)
    print("[Chat] finish_reason:", response.choices[0].finish_reason)
    print("[Chat] usage:", response.usage)
    return text


def stream_chat_example(prompt: str = STREAM_PROMPT) -> None:
    print("[ChatStream] ", end="", flush=True)
    start, first, usage = time.time(), None, None
    stream = client.chat.completions.create(
        model=MODEL_ID, messages=[{"role": "user", "content": prompt}],
        max_tokens=MAX_OUTPUT, stream=True, stream_options={"include_usage": True},
        **_effort_kw())
    for chunk in stream:
        if chunk.usage:
            usage = chunk.usage
        if chunk.choices and chunk.choices[0].delta.content:
            first = first or time.time() - start
            print(chunk.choices[0].delta.content, end="", flush=True)
    print(f"\n[ChatStream] first answer token {first or 0:.1f}s, total {time.time() - start:.1f}s")
    print(f"[ChatStream] usage: {usage}")


def tool_use_example() -> str:
    tools = [{"type": "function", "function": {
        "name": "get_weather", "description": "Get the current weather for a city.",
        "parameters": WEATHER_PARAMETERS}}]
    messages = [{"role": "user", "content": WEATHER_QUESTION}]
    while True:
        response = client.chat.completions.create(
            model=MODEL_ID, messages=messages, tools=tools,
            max_tokens=MAX_OUTPUT, **_effort_kw())
        message = response.choices[0].message
        if not message.tool_calls:
            print("[ToolUse] final:", message.content)
            return message.content
        messages.append(message.model_dump(exclude_none=True))
        for call in message.tool_calls:
            args = json.loads(call.function.arguments)
            print(f"[ToolUse] tool_call: {call.function.name}({args})")
            messages.append({"role": "tool", "tool_call_id": call.id,
                             "content": json.dumps(get_weather(**args))})


# ===========================================================================
# Responses API
# ===========================================================================

def responses_example(prompt: str = DEFAULT_PROMPT) -> str:
    kw = {"reasoning": {"effort": EFFORT}} if EFFORT else {}
    response = client.responses.create(
        model=MODEL_ID, instructions="You are a concise assistant.", input=prompt,
        max_output_tokens=MAX_OUTPUT, **kw)
    print("[Responses]", response.output_text)
    print("[Responses] status:", response.status, "usage:", response.usage)
    return response.output_text


def structured_output_example() -> dict:
    schema = {
        "type": "object",
        "properties": {
            "service": {"type": "string"},
            "purpose": {"type": "string"},
            "typical_use_cases": {"type": "array", "items": {"type": "string"}},
            "is_serverless": {"type": "boolean"},
        },
        "required": ["service", "purpose", "typical_use_cases", "is_serverless"],
        "additionalProperties": False,
    }
    kw = {"reasoning": {"effort": _efforts()[0]}} if _efforts() else {}
    response = client.responses.create(
        model=MODEL_ID, input="Summarize Amazon EventBridge for a new team member.",
        max_output_tokens=MAX_OUTPUT, **kw,
        text={"format": {"type": "json_schema", "name": "service_summary",
                         "schema": schema, "strict": True}})
    parsed = json.loads(response.output_text)
    print("[Structured]", json.dumps(parsed, indent=2, ensure_ascii=False))
    return parsed


# ===========================================================================
# GLM-specific checks
# ===========================================================================

def effort_comparison(prompt: str = CODING_TASK) -> None:
    """Same task at every effort level the model accepts."""
    efforts = _efforts()
    if not efforts:
        sys.exit(f"{MODEL_ID} has no configurable reasoning effort")
    tier = PRICES["us"] if MODEL_ID.startswith("us.") else PRICES["global"]
    for effort in efforts:
        start = time.time()
        r = client.chat.completions.create(
            model=MODEL_ID, messages=[{"role": "user", "content": prompt}],
            max_tokens=MAX_OUTPUT, reasoning_effort=effort)
        s, u = time.time() - start, r.usage
        reasoning = _reasoning_tokens(u)
        cost = (u.prompt_tokens * tier["input"] + u.completion_tokens * tier["output"]) / 1e6
        print(f"[Effort] {effort:8} {s:5.1f}s out={u.completion_tokens} "
              f"reasoning={reasoning} tok/s={u.completion_tokens / s:.0f} "
              f"usd~{cost:.5f} finish={r.choices[0].finish_reason}")


REVIEW_RULES = "You are a senior AWS code reviewer. Apply these review rules:\n" + "\n".join(
    f"{i}. Rule {i}: check that resource {i} follows least privilege, has encryption "
    f"at rest and in transit, emits structured logs, is tagged with owner and cost "
    f"center, and is covered by an automated test before it is merged."
    for i in range(1, 41))


def cache_example() -> None:
    """Explicit prompt caching on Chat Completions (min 1,024 tokens per checkpoint)."""
    def ask(question: str):
        return client.chat.completions.create(
            model=MODEL_ID, max_tokens=MAX_OUTPUT, **_effort_kw(_efforts()[0] if _efforts() else None),
            extra_body={"prompt_cache_options": {"mode": "explicit"}},
            messages=[
                {"role": "system", "content": [{
                    "type": "text", "text": REVIEW_RULES,
                    "prompt_cache_breakpoint": {"mode": "explicit"}}]},
                {"role": "user", "content": question}])
    for label, q in (("call-1", "Review: a Lambda with an IAM role that allows s3:* on *."),
                     ("call-2", "Review: an S3 bucket without default encryption.")):
        u = ask(q).usage
        d = getattr(u, "prompt_tokens_details", None)
        cached = getattr(d, "cached_tokens", 0) or 0
        written = getattr(d, "cache_write_tokens", 0) or 0
        verdict = "HIT" if cached else ("WROTE CACHE" if written else "no caching")
        print(f"[Cache] {label}: prompt={u.prompt_tokens} cached={cached} "
              f"written={written} -> {verdict}")


def converse_example(prompt: str = "Explain idempotency in one paragraph.") -> str:
    import boto3

    extra = {"additionalModelRequestFields": {"reasoning_effort": EFFORT}} if EFFORT else {}
    r = boto3.client("bedrock-runtime", region_name=REGION).converse(
        modelId=MODEL_ID, messages=[{"role": "user", "content": [{"text": prompt}]}],
        inferenceConfig={"maxTokens": MAX_OUTPUT}, **extra)
    text = "".join(b.get("text", "") for b in r["output"]["message"]["content"])
    print("[Converse]", text)
    print("[Converse] stopReason:", r["stopReason"], "usage:", r["usage"])
    return text


# ===========================================================================
# Build cases: one-shot generation of a complete HTML artifact
# ===========================================================================

with open(os.path.join(HERE, "..", "Amazon", "ergo_transformer_video.py"), encoding="utf-8") as f:
    # Reuse Ergo's exact storyboard so the two models are compared on one prompt.
    VIDEO_PROMPT = re.search(r'^PROMPT = """(.*?)^"""', f.read(), re.S | re.M).group(1)

FPS_PROMPT = """
请制作一个第一视角射击（FPS）网页游戏，以单个 HTML 文件交付。

## 硬性约束
- 只输出一个完整的 HTML 文件（从 <!DOCTYPE html> 到 </html>），不要任何解释文字、不要 Markdown 代码块标记。
- 完全自包含：不引用任何外部资源（无 CDN、无 three.js、无图片/字体/音频文件）。用 Canvas 2D 光线投射（raycasting，类似 Wolfenstein 3D）或原生 WebGL 自己实现 3D 渲染。
- 画面 16:9 自适应窗口，60fps 流畅。

## 玩法
- 开始界面：标题、操作说明、"点击开始"按钮；点击后进入 Pointer Lock。
- 操作：WASD 移动、鼠标左右转向、左键射击、R 换弹、Esc 暂停；不支持 Pointer Lock 时可用方向键转向、空格射击。
- 地图：至少 16x16 的网格迷宫，墙体有贴图感（程序化纹理或按方向明暗区分），带地板/天花板渐变和距离雾。
- 敌人：至少 3 波，每波敌人数量递增；敌人是朝向玩家的精灵（sprite），会寻路靠近玩家并在近距离攻击；被击中有闪烁反馈，死亡有倒地动画。
- 武器：屏幕下方第一视角枪械，射击有后坐力动画和枪口火光；弹匣容量 12，换弹约 1 秒。
- 命中判定：屏幕中心准星的射线检测，必须被墙遮挡（不能隔墙击杀）。
- HUD：生命值、弹药、当前波次、击杀数、小地图（显示玩家位置与朝向、敌人点位）。
- 音效：用 Web Audio API 合成射击、命中、受伤音效。
- 结束：生命为 0 显示 Game Over 与得分，可按回车重开；清完全部波次显示胜利画面。

## 可测试性
- 暴露调试句柄 window.game = {
    state(): 返回 {mode, wave, hp, ammo, kills, enemiesAlive, player:{x,y,angle}},
    start(), step(dt): 推进指定秒数的模拟（暂停实时循环时使用），
    setInput({forward, back, left, right, turn, fire}): 程序化输入,
    teleport(x, y, angle), spawnEnemyAt(x, y),
    rayHit(): 返回准星射线命中的对象 {type:'wall'|'enemy'|'none', distance}
  }
  这些函数必须真实驱动游戏逻辑，以便自动化测试断言规则。
"""

PELICAN_PROMPT = """
生成一段10s短视频，一只鹈鹕正在骑自行车向前行进，持续蹬踏，前后车轮同步旋转，双脚自然踩踏踏板，身体随骑行轻微晃动。开场为侧面镜头，鹈鹕稳定骑车前进，镜头平滑跟随；随后镜头自然切换到前视角，鹈鹕沿 S 形路线骑行，车把明显左右转向，前轮随方向自然偏转，能清楚看出车头变化。鹈鹕双脚始终连续踩踏板，动作流畅连贯，前后车轮持续旋转，画面清晰，真实有趣的短视频风格。

## 交付方式（你输出的是代码，不是视频文件）
- 把上面的短视频实现为一个 10 秒循环的动画，以单个 HTML 文件交付：只输出从 <!DOCTYPE html> 到 </html> 的完整文件，不要解释文字、不要 Markdown 代码块标记。
- 完全自包含：内联 SVG/Canvas/CSS/JS，不引用任何外部资源。画面 16:9，固定 viewBox 1280x720 并等比缩放居中。
- 所有运动由一个纯函数 state(t) 计算（t 为秒），渲染只读取它，保证同一 t 永远画出同一帧。
- 暴露调试句柄：
  window.explainer = { DURATION: 10, scenes: [{id, title, start, end}], seek(t), play(), pause(), get time() }
    （seek(t) 必须确定性地渲染 t 秒那一帧，用于逐帧录制 mp4）
  window.pelican = { sample(t) }，返回 t 秒时的运动学状态，至少包含：
    scene（"side" 或 "front"）、crankDeg（曲柄累计角度，随时间单调递增）、
    frontWheelDeg、rearWheelDeg（前后轮累计转角）、
    footL、footR、pedalL、pedalR（同一坐标系下的 {x, y}，用于验证脚始终在踏板上）、
    handlebarDeg（车把转角，带正负号）、frontWheelSteerDeg（前轮偏转角）、bodySwayDeg（身体晃动角）
  这些值必须真实驱动画面，以便自动化测试断言规则。
"""

BUILDS = {"video": ("glm_transformer_explainer.html", VIDEO_PROMPT),
          "video-pelican": ("glm_pelican_bicycle.html", PELICAN_PROMPT),
          "fps": ("glm_fps_game.html", FPS_PROMPT)}


def build_example(kind: str, out: str | None = None) -> str:
    """Stream one complete HTML file for *kind* and save it."""
    if kind not in BUILDS:
        sys.exit(f"build: choose one of {', '.join(BUILDS)}")
    default_name, prompt = BUILDS[kind]
    out = out or os.path.join(HERE, default_name)
    budget = int(os.getenv("GLM_BUILD_MAX_OUTPUT_TOKENS", "65536"))
    print(f"# build {kind}: model={MODEL_ID} effort={EFFORT} max_output={budget}")
    start, first, parts, usage, finish = time.time(), None, [], None, None
    stream = client.chat.completions.create(
        model=MODEL_ID, max_tokens=budget, stream=True,
        stream_options={"include_usage": True}, **_effort_kw(),
        messages=[{"role": "system", "content": "You are a senior front-end engineer "
                   "and game/animation developer. Output only the requested file."},
                  {"role": "user", "content": prompt}])
    for chunk in stream:
        if chunk.usage:
            usage = chunk.usage
        if chunk.choices:
            choice = chunk.choices[0]
            if choice.delta.content:
                first = first or time.time() - start
                parts.append(choice.delta.content)
            finish = choice.finish_reason or finish
    elapsed = time.time() - start
    text = "".join(parts)
    print(f"# finish={finish} first_token={first or 0:.1f}s total={elapsed:.1f}s usage={usage}")
    match = re.search(r"<!DOCTYPE html>.*</html>", text, re.S | re.I)
    if not match:
        sys.exit("no complete <!DOCTYPE html> ... </html> document in the output")
    with open(out, "w", encoding="utf-8") as f:
        f.write(match.group(0))
    print(f"# wrote {out} ({len(match.group(0)):,} chars)")
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description="Z.ai GLM 5.x on Amazon Bedrock.")
    parser.add_argument("mode", nargs="?", default="basic",
                        help="check | basic | stream | tools | responses | structured | "
                             "effort | cache | converse | build {video [transformer|pelican] | fps}. Anything else "
                             "is a prompt for 'basic'.")
    parser.add_argument("extra", nargs="*")
    args = parser.parse_args()
    print(f"# model={MODEL_ID}  endpoint={BASE_URL}  effort={EFFORT}  max_output={MAX_OUTPUT}")
    modes = {"check": check_access, "basic": chat_example, "stream": stream_chat_example,
             "tools": tool_use_example, "responses": responses_example,
             "structured": structured_output_example, "effort": effort_comparison,
             "cache": cache_example, "converse": converse_example}
    if args.mode == "build":
        kind = args.extra[0] if args.extra else "video"
        sub = args.extra[1] if len(args.extra) > 1 else "transformer"
        if kind == "video" and sub == "pelican":
            kind = "video-pelican"
        elif kind == "video" and sub != "transformer":
            sys.exit("build video: choose transformer (default) or pelican")
        build_example(kind, os.getenv("GLM_BUILD_OUT"))
    elif args.mode in modes:
        modes[args.mode]()
    else:
        chat_example(" ".join([args.mode, *args.extra]))


if __name__ == "__main__":
    main()
