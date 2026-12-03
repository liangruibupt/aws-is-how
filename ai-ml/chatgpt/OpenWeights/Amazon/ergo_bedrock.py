"""
Amazon Ergo-1.0 on Amazon Bedrock via the OpenAI-compatible APIs.

Bedrock Deployment is 1P4D, 5 x trn3 host to deploy. Use the Decart DOS Framework and Trn3SR.

TRN3 SRAM refers to Amazon's Trainium3SR (Trn3SR), a disaggregated AI inference system announced at 
AWS re:Invent 2026 that pairs AWS Trainium3 chips with a specialized static random-access memory (SRAM) processor.

Amazon Ergo-1.0 is Amazon's open-weight model for agentic coding and
professional work, designed for complex, long-running tasks. It is a
mixture-of-experts transformer with 1.1T total parameters and 55B active per
token. On Bedrock it is reached through an OpenAI-compatible surface, so you use
the official `openai` SDK (NOT the `anthropic` SDK). The weights are also on
Hugging Face for self-hosting and can be fine-tuned on SageMaker AI.

Model card (AWS, launched 2026-12-01, GA):
  https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
Coding tools setup (OpenCode / Codex CLI / Claude Code via LiteLLM / Kiro):
  https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0-coding-tools.html
Announcement:
  https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-ergo-open-weight-foundation-model-amazon-bedrock/

KEY FACTS (verified against the model card):
  * Endpoint: bedrock-runtime
        base_url = https://bedrock-runtime.{region}.amazonaws.com/openai/v1
    Model IDs — cross-Region inference (CRIS) only; in-Region is NOT supported,
    and the bare `amazon.ergo-1.0` id returns
    "400 Invocation of model ID amazon.ergo-1.0 with in-region isn't supported":
        global.amazon.ergo-1.0  (Global CRIS — any commercial Region; ~10%
                                 cheaper; this file's default)
        us.amazon.ergo-1.0      (US Geo CRIS — routes only among us-east-1,
                                 us-east-2, us-west-1, us-west-2)
    Not available in China Regions.
  * APIs: Responses, Chat Completions, Converse, InvokeModel. The coding-tools
    guide uses Chat Completions (OpenCode) and Responses (Codex, LiteLLM).
  * ALWAYS REASONS. reasoning_effort = low | medium | high | xhigh | max;
    "none" returns a 400. Reasoning consumes part of the output budget, so set
    the output limit to AT LEAST 8,192 tokens — below that you can get an empty
    answer with finish_reason "length" / status "incomplete". Each request
    reserves its full output limit against your quota, so don't over-ask.
  * Context window: 1M tokens (1,048,568 in the tool configs). Max output:
    131,072 tokens. Knowledge cutoff: May 2026. Input/output: TEXT only.
  * Supported: response streaming, implicit + explicit prompt caching,
    client-side tool use, web search (server-side tool), structured outputs,
    system prompts, invocation logs, Guardrails, summarized reasoning, batch
    inference, application inference profiles. NOT supported: Knowledge Bases,
    intelligent prompt routing, Count tokens, watermarking.
  * Web Search (verified by the `websearch` mode): Responses API only. Bedrock
    runs the searches inside one call; no client tool loop. The work splits
    across two places:
      - Source Region (where you send the request): must be us-east-1,
        us-east-2 or us-west-2. Search/Fetch, authorization and CloudTrail
        stay here. Web Search itself never leaves this Region.
      - Inference Region (where the model runs, prompt + search results
        included): chosen by the profile. us.amazon.ergo-1.0 keeps it among
        us-east-1/us-east-2/us-west-1/us-west-2, so data stays in the US;
        global.amazon.ergo-1.0 can route it to any supported Region
        worldwide, including Europe and Asia Pacific.
    Use the us. profile if the grounded content must stay in the US.
        https://docs.aws.amazon.com/bedrock/latest/userguide/web-search.html
  * Pricing per 1M tokens, Standard tier — Global CRIS: $1.00 in / $3.00 out,
    $0.03 cache read, $1.25 cache write (30 min). US CRIS: $1.10 / $3.30,
    $0.033 / $1.375. Standard, Flex and Batch tiers are the same rate.
  * IAM: bedrock:InvokeModel + bedrock:InvokeModelWithResponseStream on
    inference-profile/us.amazon.ergo-1.0, inference-profile/global.amazon.ergo-1.0
    and foundation-model/amazon.ergo-1.0.
  * Zero Data Retention and Zero Operator Access on Bedrock; AWS IP indemnity
    covers outputs of GA Amazon models including Ergo.

Auth: a long-term Amazon Bedrock API key exposed to the OpenAI SDK as a bearer
token, or a short-term token from aws-bedrock-token-generator (uses your normal
AWS credential chain). Env vars:
    export OPENAI_API_KEY="<your Bedrock API key>"     # or AWS_BEARER_TOKEN_BEDROCK
    export AWS_REGION="us-west-2"
    export BEDROCK_ERGO_MODEL_ID="global.amazon.ergo-1.0"
    export ERGO_REASONING_EFFORT="medium"
If no key is set, this script falls back to aws_bedrock_token_generator.

Usage:
  # Chat Completions
  python ergo_bedrock.py                       # basic, non-streaming
  python ergo_bedrock.py basic
  python ergo_bedrock.py stream                # streaming
  python ergo_bedrock.py tools                 # function-calling loop

  # Responses API
  python ergo_bedrock.py responses             # basic + reasoning summary
  python ergo_bedrock.py responses-stream      # streaming
  python ergo_bedrock.py responses-tools       # function-calling loop
  python ergo_bedrock.py structured            # structured output (JSON schema)

  # Ergo-specific checks
  python ergo_bedrock.py effort                # same task at low/medium/high:
                                               # latency, reasoning tokens, speed
  python ergo_bedrock.py budget                # why max output must be >= 8,192
  python ergo_bedrock.py cache                 # explicit prompt cache write + hit
  python ergo_bedrock.py websearch             # Bedrock Web Search (server-side tool)
  python ergo_bedrock.py websearch "question"  # same, with your own question
  python ergo_bedrock.py converse              # boto3 Converse with the same model

  python ergo_bedrock.py "your question here"  # basic demo, your prompt

Prereqs:
  pip install -U openai boto3
  pip install -U aws-bedrock-token-generator   # optional, for short-term tokens
"""

import argparse
import json
import os
import sys
import time

from openai import OpenAI

REGION = os.getenv("AWS_REGION", "us-west-2")
MODEL_ID = os.getenv("BEDROCK_ERGO_MODEL_ID", "global.amazon.ergo-1.0")
BASE_URL = os.getenv(
    "OPENAI_BASE_URL", f"https://bedrock-runtime.{REGION}.amazonaws.com/openai/v1"
)
# Ergo always reasons; "none" is rejected with a 400.
EFFORT = os.getenv("ERGO_REASONING_EFFORT", "medium")
# Reasoning tokens come out of this budget; the model card says keep it >= 8192.
MAX_OUTPUT = int(os.getenv("ERGO_MAX_OUTPUT_TOKENS", "16384"))

# Standard-tier list prices per 1M tokens, from the model card.
PRICES = {
    "global": {"input": 1.00, "output": 3.00, "cache_read": 0.03, "cache_write": 1.25},
    "us": {"input": 1.10, "output": 3.30, "cache_read": 0.033, "cache_write": 1.375},
}


def _api_key() -> str:
    """Long-term Bedrock API key if present, else a short-term bearer token."""
    key = os.getenv("OPENAI_API_KEY") or os.getenv("AWS_BEARER_TOKEN_BEDROCK")
    if key:
        return key
    # Falls back to the normal AWS credential chain (profile, SSO, role, ...).
    from aws_bedrock_token_generator import provide_token

    return provide_token(region=REGION)


client = OpenAI(base_url=BASE_URL, api_key=_api_key())

# Default prompts for the basic and stream demos (override basic via CLI).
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

# Shared tool schema body, reused by the Chat Completions and Responses demos.
WEATHER_PARAMETERS = {
    "type": "object",
    "properties": {
        "location": {"type": "string", "description": "City name, e.g. Tokyo"},
        "unit": {
            "type": "string",
            "enum": ["celsius", "fahrenheit"],
            "description": "Temperature unit",
        },
    },
    "required": ["location"],
    "additionalProperties": False,
}
WEATHER_QUESTION = "What's the weather in Tokyo and in Paris? Compare them in one sentence."

# A small coding task: the model's target workload, short enough to compare efforts.
CODING_TASK = (
    "Write a Python function `merge_intervals(intervals: list[tuple[int, int]]) -> "
    "list[tuple[int, int]]` that merges overlapping closed intervals. Handle empty "
    "input and unsorted input. Return only the code with a docstring and three "
    "doctest examples."
)


def get_weather(location: str, unit: str = "celsius") -> dict:
    """Stub tool implementation (your real code would call an API)."""
    fake = {
        "Tokyo": {"temp": 22, "condition": "clear"},
        "Paris": {"temp": 14, "condition": "rainy"},
    }
    data = fake.get(location, {"temp": 20, "condition": "unknown"})
    return {"location": location, "unit": unit, **data}


def _reasoning_tokens(usage: object) -> int:
    """Reasoning tokens from a Chat Completions or Responses usage object."""
    details = getattr(usage, "completion_tokens_details", None) or getattr(
        usage, "output_tokens_details", None
    )
    return getattr(details, "reasoning_tokens", 0) or 0


# ===========================================================================
# Chat Completions API
# ===========================================================================

def chat_example(prompt: str = DEFAULT_PROMPT) -> str:
    """Non-streaming Chat Completions call on the bedrock-runtime endpoint."""
    response = client.chat.completions.create(
        model=MODEL_ID,
        messages=[
            {"role": "system", "content": "You are a concise assistant."},
            {"role": "user", "content": prompt},
        ],
        reasoning_effort=EFFORT,          # low | medium | high | xhigh | max
        max_completion_tokens=MAX_OUTPUT,  # reasoning uses part of this
        # service_tier="flex",  # optional; same price as standard per the card
    )

    text = response.choices[0].message.content
    print("[Chat]", text)
    print("[Chat] finish_reason:", response.choices[0].finish_reason)
    print("[Chat] usage:", response.usage)
    return text


def stream_chat_example(prompt: str = STREAM_PROMPT) -> None:
    """Stream output via Chat Completions on the bedrock-runtime endpoint."""
    print("[ChatStream] ", end="", flush=True)
    start = time.time()
    first_token = None
    stream = client.chat.completions.create(
        model=MODEL_ID,
        messages=[{"role": "user", "content": prompt}],
        reasoning_effort=EFFORT,
        max_completion_tokens=MAX_OUTPUT,
        stream=True,
        # Ask for a usage record on the final (otherwise empty) chunk.
        stream_options={"include_usage": True},
    )
    usage = None
    for chunk in stream:
        if chunk.usage:  # final chunk carries usage, no choices
            usage = chunk.usage
        if chunk.choices and chunk.choices[0].delta.content:
            if first_token is None:
                first_token = time.time() - start  # includes the reasoning phase
            print(chunk.choices[0].delta.content, end="", flush=True)
    total = time.time() - start
    print(f"\n[ChatStream] first answer token after {first_token or 0:.1f}s, "
          f"total {total:.1f}s")
    print(f"[ChatStream] usage: {usage}")


# Client-side tool use: the model never runs your tool. The loop is: ask ->
# model returns tool_calls -> you run them -> append one "tool" message per
# call -> repeat until the model answers with no tool_calls.
def tool_use_example() -> str:
    """Run a full tool-use loop on Chat Completions."""
    tools = [
        {
            "type": "function",
            "function": {
                "name": "get_weather",
                "description": "Get the current weather for a city.",
                "parameters": WEATHER_PARAMETERS,
            },
        }
    ]
    messages = [{"role": "user", "content": WEATHER_QUESTION}]

    while True:
        response = client.chat.completions.create(
            model=MODEL_ID,
            messages=messages,
            tools=tools,
            reasoning_effort=EFFORT,
            max_completion_tokens=MAX_OUTPUT,
        )
        message = response.choices[0].message

        if not message.tool_calls:
            print("[ToolUse] final:", message.content)
            return message.content

        # Replay the assistant turn verbatim, then answer each tool call.
        messages.append(message.model_dump(exclude_none=True))
        for call in message.tool_calls:
            args = json.loads(call.function.arguments)  # arguments is a JSON string
            print(f"[ToolUse] tool_call: {call.function.name}({args})")
            result = get_weather(**args)
            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": call.id,  # must match the tool_call's id
                    "content": json.dumps(result),
                }
            )


# ===========================================================================
# Responses API
# ===========================================================================

def responses_example(prompt: str = DEFAULT_PROMPT) -> str:
    """Responses API call with a reasoning summary (Ergo supports summaries)."""
    response = client.responses.create(
        model=MODEL_ID,
        instructions="You are a concise assistant.",  # Responses API "system" slot
        input=prompt,
        reasoning={"effort": EFFORT, "summary": "auto"},
        max_output_tokens=MAX_OUTPUT,
    )

    for item in response.output:
        if item.type == "reasoning":
            for part in item.summary or []:
                print("[Responses] reasoning summary:", part.text.strip())
    print("[Responses]", response.output_text)
    print("[Responses] status:", response.status)
    print("[Responses] usage:", response.usage)
    return response.output_text


def stream_responses_example(prompt: str = STREAM_PROMPT) -> None:
    """Stream output via the Responses API."""
    print("[ResponsesStream] ", end="", flush=True)
    with client.responses.stream(
        model=MODEL_ID,
        input=prompt,
        reasoning={"effort": EFFORT},
        max_output_tokens=MAX_OUTPUT,
    ) as stream:
        for event in stream:
            if event.type == "response.output_text.delta":
                print(event.delta, end="", flush=True)
        final = stream.get_final_response()
    print(f"\n[ResponsesStream] status: {final.status}, "
          f"output_tokens: {final.usage.output_tokens} "
          f"(reasoning {_reasoning_tokens(final.usage)})")


def responses_tool_use_example() -> str:
    """Run a full tool-use loop on the Responses API."""
    # Flat function-tool shape — contrast with the nested Chat Completions form.
    tools = [
        {
            "type": "function",
            "name": "get_weather",
            "description": "Get the current weather for a city.",
            "parameters": WEATHER_PARAMETERS,
        }
    ]
    # Stateless: carry the full context, including reasoning items, ourselves.
    input_list = [{"role": "user", "content": WEATHER_QUESTION}]

    while True:
        response = client.responses.create(
            model=MODEL_ID,
            tools=tools,
            input=input_list,
            reasoning={"effort": EFFORT},
            max_output_tokens=MAX_OUTPUT,
        )

        # Append every output item (reasoning + function calls) before answering.
        input_list += response.output

        function_calls = [item for item in response.output if item.type == "function_call"]
        if not function_calls:
            print("[ResponsesToolUse] final:", response.output_text)
            return response.output_text

        for call in function_calls:
            args = json.loads(call.arguments)  # arguments is a JSON string
            print(f"[ResponsesToolUse] function_call: {call.name}({args})")
            result = get_weather(**args)
            input_list.append(
                {
                    "type": "function_call_output",
                    "call_id": call.call_id,  # match the function_call's call_id
                    "output": json.dumps(result),
                }
            )


def structured_output_example() -> dict:
    """Structured outputs: constrain the answer to a JSON schema."""
    schema = {
        "type": "object",
        "properties": {
            "service": {"type": "string"},
            "purpose": {"type": "string"},
            "typical_use_cases": {
                "type": "array",
                "items": {"type": "string"},
                "description": "Three short use cases",
            },
            "is_serverless": {"type": "boolean"},
        },
        "required": ["service", "purpose", "typical_use_cases", "is_serverless"],
        "additionalProperties": False,
    }

    response = client.responses.create(
        model=MODEL_ID,
        input="Summarize Amazon EventBridge for a new team member.",
        reasoning={"effort": "low"},
        max_output_tokens=MAX_OUTPUT,
        text={
            "format": {
                "type": "json_schema",
                "name": "service_summary",
                "schema": schema,
                "strict": True,
            }
        },
    )

    parsed = json.loads(response.output_text)
    print("[Structured]", json.dumps(parsed, indent=2, ensure_ascii=False))
    return parsed


# ===========================================================================
# Ergo-specific checks
# ===========================================================================

def effort_comparison(prompt: str = CODING_TASK) -> list[dict]:
    """Run the same coding task at three efforts and compare cost and speed.

    Output speed is measured as output tokens / wall time; wall time includes
    the reasoning phase and network, so it is a lower bound on decode speed.
    """
    rows = []
    for effort in ("low", "medium", "high"):
        start = time.time()
        response = client.chat.completions.create(
            model=MODEL_ID,
            messages=[{"role": "user", "content": prompt}],
            reasoning_effort=effort,
            max_completion_tokens=MAX_OUTPUT,
        )
        elapsed = time.time() - start
        usage = response.usage
        reasoning = _reasoning_tokens(usage)
        tier = PRICES["us"] if MODEL_ID.startswith("us.") else PRICES["global"]
        cost = (usage.prompt_tokens * tier["input"]
                + usage.completion_tokens * tier["output"]) / 1_000_000
        rows.append({
            "effort": effort,
            "seconds": round(elapsed, 1),
            "output_tokens": usage.completion_tokens,
            "reasoning_tokens": reasoning,
            "answer_tokens": usage.completion_tokens - reasoning,
            "tokens_per_s": round(usage.completion_tokens / elapsed),
            "usd": round(cost, 5),
            "finish": response.choices[0].finish_reason,
        })
        print(f"[Effort] {rows[-1]}")
    print("[Effort] last answer:\n" + (response.choices[0].message.content or ""))
    return rows


def budget_example() -> None:
    """Show why the output budget must leave room for reasoning.

    With a tiny max_completion_tokens the model can spend the whole budget on
    reasoning and return an empty answer with finish_reason="length".
    """
    for budget in (256, 8192):
        response = client.chat.completions.create(
            model=MODEL_ID,
            messages=[{"role": "user", "content": CODING_TASK}],
            reasoning_effort="high",
            max_completion_tokens=budget,
        )
        choice = response.choices[0]
        text = choice.message.content or ""
        print(f"[Budget] max_completion_tokens={budget}: finish={choice.finish_reason} "
              f"reasoning={_reasoning_tokens(response.usage)} "
              f"answer_chars={len(text)}")


# Long, stable system prompt so the cached prefix clears the 1,024-token minimum.
REVIEW_RULES = "You are a senior AWS code reviewer. Apply these review rules:\n" + "\n".join(
    f"{i}. Rule {i}: check that resource {i} follows least privilege, has encryption "
    f"at rest and in transit, emits structured logs, is tagged with owner and cost "
    f"center, and is covered by an automated test before it is merged."
    for i in range(1, 41)
)


def cache_example() -> None:
    """Explicit prompt caching on the Responses API: write once, then hit."""
    def ask(question: str) -> object:
        return client.responses.create(
            model=MODEL_ID,
            reasoning={"effort": "low"},
            max_output_tokens=MAX_OUTPUT,
            extra_body={"prompt_cache_options": {"mode": "explicit"}},
            input=[
                {"type": "message", "role": "system", "content": [{
                    "type": "input_text",
                    "text": REVIEW_RULES,
                    # End of the reusable prefix; content after it can change.
                    "prompt_cache_breakpoint": {"mode": "explicit"},
                }]},
                {"type": "message", "role": "user",
                 "content": [{"type": "input_text", "text": question}]},
            ],
        )

    for label, question in (
        ("call-1", "Review: a Lambda with an IAM role that allows s3:* on *."),
        ("call-2", "Review: an S3 bucket without default encryption."),
    ):
        response = ask(question)
        details = getattr(response.usage, "input_tokens_details", None)
        cached = getattr(details, "cached_tokens", 0) or 0
        written = getattr(details, "cache_write_tokens", 0) or 0
        verdict = "HIT" if cached else ("WROTE CACHE" if written else "no caching")
        # input_tokens INCLUDES cached and written tokens on this API.
        print(f"[Cache] {label}: input={response.usage.input_tokens} "
              f"cached={cached} written={written} -> {verdict}")


WEBSEARCH_PROMPT = "What are the most significant AWS launches announced this month?"
WEBSEARCH_REGIONS = ("us-east-1", "us-east-2", "us-west-2")


def websearch_example(prompt: str = WEBSEARCH_PROMPT) -> str:
    """Bedrock Web Search: a server-side tool, run by Bedrock, not by you.

    Unlike `tools`/`responses-tools`, there is no client loop: Bedrock runs the
    searches inside the single Responses call and returns `web_search_call`
    items plus `url_citation` annotations on the answer. Responses API only,
    not Chat Completions or Converse. The request must be sent to us-east-1,
    us-east-2 or us-west-2 (where Search/Fetch run). Model inference follows
    the profile: us.amazon.ergo-1.0 stays in the US, global.amazon.ergo-1.0
    (this file's default) may run outside the US.
    IAM: bedrock-websearch:InvokeSearch + bedrock-websearch:InvokeFetch
    (both in AmazonBedrockFullAccess).
    """
    if REGION not in WEBSEARCH_REGIONS:
        print(f"[WebSearch] warning: Web Search is only offered from "
              f"{', '.join(WEBSEARCH_REGIONS)}; AWS_REGION={REGION}")
    if MODEL_ID.startswith("global."):
        print("[WebSearch] note: global profile, so model inference (prompt + "
              "search results) may run outside the US. Use us.amazon.ergo-1.0 "
              "to keep it in the US.")
    start = time.time()
    response = client.responses.create(
        model=MODEL_ID,
        input=prompt,
        # external_web_access=False: Fetch uses only the Bedrock web index and
        # cache, so data stays in AWS and the bedrock-websearch:ExternalWebAccess
        # permission is not needed. Its default (True) without that permission
        # makes every Fetch fail silently while the request still returns 200.
        tools=[{"type": "web_search", "external_web_access": False}],
        reasoning={"effort": EFFORT},
        max_output_tokens=MAX_OUTPUT,
    )
    elapsed = time.time() - start

    citations = []
    for item in response.output:
        if item.type == "web_search_call":
            action = getattr(item, "action", None)
            kind = getattr(action, "type", "?")
            detail = getattr(action, "query", None) or getattr(action, "url", None) or ""
            print(f"[WebSearch] web_search_call: {kind} {detail!r} -> {item.status}")
        elif item.type == "message":
            for part in item.content:
                for ann in getattr(part, "annotations", None) or []:
                    if ann.type == "url_citation":
                        citations.append((ann.title, ann.url))

    print("[WebSearch]", response.output_text)
    # Bedrock's terms require keeping the source links when you show the answer.
    print(f"[WebSearch] citations ({len(citations)}):")
    for title, url in dict.fromkeys(citations):
        print(f"  - {title}: {url}")
    print(f"[WebSearch] status: {response.status}, {elapsed:.1f}s")
    print("[WebSearch] usage:", response.usage)
    return response.output_text


def converse_example(prompt: str = "Explain idempotency in one paragraph.") -> str:
    """Same model through boto3 Converse (AWS SDK, SigV4 credentials)."""
    import boto3

    runtime = boto3.client("bedrock-runtime", region_name=REGION)
    response = runtime.converse(
        modelId=MODEL_ID,
        messages=[{"role": "user", "content": [{"text": prompt}]}],
        inferenceConfig={"maxTokens": MAX_OUTPUT},
    )
    blocks = response["output"]["message"]["content"]
    text = "".join(b.get("text", "") for b in blocks)
    print("[Converse]", text)
    print("[Converse] stopReason:", response["stopReason"], "usage:", response["usage"])
    return text


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Amazon Ergo-1.0 on Amazon Bedrock (bedrock-runtime).",
    )
    parser.add_argument(
        "mode",
        nargs="?",
        default="basic",
        help="Chat Completions: basic | stream | tools. Responses: responses | "
             "responses-stream | responses-tools | structured. Ergo checks: "
             "effort | budget | cache | websearch | converse. Anything else is treated as a "
             "prompt for the 'basic' demo.",
    )
    parser.add_argument("extra", nargs="*", help="Rest of a custom prompt.")
    args = parser.parse_args()

    print(f"# model={MODEL_ID}  endpoint={BASE_URL}  effort={EFFORT}  max_output={MAX_OUTPUT}")

    modes = {
        "basic": chat_example,
        "stream": stream_chat_example,
        "tools": tool_use_example,
        "responses": responses_example,
        "responses-stream": stream_responses_example,
        "responses-tools": responses_tool_use_example,
        "structured": structured_output_example,
        "effort": effort_comparison,
        "budget": budget_example,
        "cache": cache_example,
        "websearch": websearch_example,
        "converse": converse_example,
    }
    if args.mode == "websearch" and args.extra:
        websearch_example(" ".join(args.extra))  # custom grounded question
    elif args.mode in modes:
        modes[args.mode]()
    else:
        # Treat the whole argument as a custom prompt for the basic demo.
        chat_example(" ".join([args.mode, *args.extra]))


if __name__ == "__main__":
    main()
