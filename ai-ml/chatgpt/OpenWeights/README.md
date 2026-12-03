# Open-weight models on AWS

Practice scripts and notebooks for open-weight models, grouped by vendor. The Bedrock scripts share one template: Chat Completions / Responses via the OpenAI SDK against `bedrock-runtime`, with a CLI mode per feature. The root [README](../../../README.md) also links the main entries.

## Amazon

| File | What it is |
| --- | --- |
| [ergo_bedrock.py](Amazon/ergo_bedrock.py) | Amazon Ergo-1.0 on Bedrock: Chat Completions, Responses, Converse, tool use, structured output, reasoning-effort comparison, output budget, explicit prompt caching, Web Search (server-side tool) |
| [ergo_transformer_video.py](Amazon/ergo_transformer_video.py) | Asks Ergo to write a 90-second animated Transformer explainer as one HTML file |
| [record_video.py](Amazon/record_video.py) | Renders any page that exposes `window.explainer` to mp4, frame by frame (Playwright + ffmpeg) |
| [transformer_explainer.html](Amazon/transformer_explainer.html) / [.mp4](Amazon/transformer_explainer.mp4) | The generated explainer and its video |

## Grok

| File | What it is |
| --- | --- |
| [grok43_bedrock_mantle.py](Grok/grok43_bedrock_mantle.py) | Grok 4.3 through the bedrock-mantle endpoint |
| [grok46_bedrock.py](Grok/grok46_bedrock.py) | Grok 4.6 on Bedrock |

## Kimi

| File | What it is |
| --- | --- |
| [kimi_k3_bedrock.py](Kimi/kimi_k3_bedrock.py) | Kimi K3 on Bedrock: Chat Completions, Responses, tools, vision, structured output, explicit prompt caching scenarios |
| [kimi_k3_coding_assistant_moon_lander.md](Kimi/kimi_k3_coding_assistant_moon_lander.md) | Building a single-file moon-lander game with Kimi K3 as the coding assistant |
| [moon_lander.html](Kimi/moon_lander.html) | The game |
| [pelican_bicycle.html](Kimi/pelican_bicycle.html) | The "pelican riding a bicycle" test as a 10-second SVG/JS animation, with a `window.pelican` headless-verification handle |

Kimi K3 and K3.1 quotas are 0 in new accounts. Request an increase in Service Quotas before running the scripts; the account must also answer the follow-up questionnaire on the support case.

## Other models

| Directory | Contents |
| --- | --- |
| [baichuan](baichuan/) | Baichuan-7B on SageMaker |
| [chatglm](chatglm/) | ChatGLM inference on SageMaker |
| [chatyuan](chatyuan/) | ChatYuan on SageMaker (bring your own script) |
| [deepseek](deepseek/) | DeepSeek-R1 deployment notebooks (SageMaker LMI, AWQ, 671B dynamic quants) and use cases |
| [qwen](qwen/) | Qwen3 quickstart scripts and a Wan 2.2 workflow |
