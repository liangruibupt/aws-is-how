"""
Ask Amazon Ergo-1.0 on Bedrock to build an animated Transformer explainer.

Ergo outputs text only, so the "video" is a self-contained HTML/SVG/JS
animation with Chinese subtitles and a scrubbable timeline. Ergo writes the
whole file in one call; record_video.py (or any screen recorder) turns it into
an mp4.

Usage:
  export AWS_PROFILE=global_ruiliang_ada AWS_REGION=us-west-2
  python ergo_transformer_video.py                  # -> transformer_explainer.html
  python ergo_transformer_video.py out.html         # custom output path

Env: same as ergo_bedrock.py (BEDROCK_ERGO_MODEL_ID, ERGO_REASONING_EFFORT, ...).
"""

import os
import re
import sys
import time

from openai import OpenAI

REGION = os.getenv("AWS_REGION", "us-west-2")
MODEL_ID = os.getenv("BEDROCK_ERGO_MODEL_ID", "global.amazon.ergo-1.0")
EFFORT = os.getenv("ERGO_REASONING_EFFORT", "high")
# A full animated page is long; reasoning also comes out of this budget.
MAX_OUTPUT = int(os.getenv("ERGO_MAX_OUTPUT_TOKENS", "65536"))

PROMPT = """
请生成一个"讲解 Transformer 工作原理"的动画短视频，以单个 HTML 文件交付。

## 硬性约束
- 只输出一个完整的 HTML 文件（从 <!DOCTYPE html> 到 </html>），不要任何解释文字、不要 Markdown 代码块标记。
- 完全自包含：内联 CSS/JS/SVG，不引用任何外部资源（无 CDN、无字体、无图片链接）。
- 画布 16:9，固定 viewBox 1280x720 的 SVG 或 1280x720 canvas，按窗口等比缩放居中，深色背景。
- 总时长约 90 秒，按时间轴自动播放、结束后停在最后一帧；底部有进度条（可点击跳转）、播放/暂停按钮、当前章节名。
- 每个场景底部显示中文字幕（讲解旁白），字幕随时间分句出现，字号足够大（>=26px），一屏不超过两行。
- 动画平滑（requestAnimationFrame + 缓动），元素出现/移动/高亮都有过渡，不要生硬跳变。
- 暴露调试句柄 window.explainer = { DURATION, scenes: [{id, title, start, end}], seek(t), play(), pause(), get time() }，
  seek(t) 必须确定性地渲染 t 秒那一帧（用于自动录屏和测试）。

## 分镜（时间仅供参考，总计约 90 秒）
1. 开场（0-6s）：标题"Transformer 是怎么工作的？"，副标题"一句话从输入到预测下一个词"。
2. 任务（6-14s）：示例句子"小猫 坐在 垫子 上 ， 因为 它 累 了"，说明模型的任务是根据前文预测下一个词。
3. 分词与词向量（14-24s）：句子拆成 token 方块，每个 token 下方展开成一列彩色小格子（向量），说明"每个词变成一个数字向量"。
4. 位置编码（24-32s）：在每个向量上叠加正弦波形状的位置信号，说明"注意力本身不知道顺序，所以要加上位置信息"。
5. 自注意力 Q/K/V（32-50s）：以"它"为例，从它的向量生成 Query，其余每个词生成 Key 和 Value；画出"它"到每个词的连线，
   连线粗细/亮度表示注意力权重，"小猫"最粗；展示 softmax 把分数变成权重，再按权重混合 Value 得到"它"的新表示。
   字幕点明：Q 问"我在找什么"，K 答"我是什么"，V 是"我能提供的信息"。
6. 多头注意力（50-60s）：并排展示 3-4 个注意力头，每个头的连线模式不同（一个关注指代、一个关注相邻词、一个关注句法），最后拼接。
7. 一个 Transformer 层（60-72s）：方框图：多头注意力 → 残差连接 + 层归一化 → 前馈网络 → 残差 + 层归一化；
   数据流用移动的小光点表示；然后同样的层堆叠 N 次。
8. 预测下一个词（72-84s）：最后一个位置的向量经过线性层 + softmax，显示候选词概率柱状图（如"了"之后："。" 最高），
   选出概率最高的词并追加到句子末尾，说明"自回归：一次生成一个词，再把它接回输入"。
9. 总结（84-90s）：三行要点：注意力让每个词看到全句、多层堆叠逐步提炼含义、一次预测一个词。

## 视觉风格
- 配色统一：Query 橙色、Key 蓝色、Value 绿色，注意力连线用渐变高亮。
- 布局清晰、留白充足，文字不重叠、不出画面边界。
- 有"讲解视频"的质感：章节切换时有标题卡淡入淡出。
"""


def _api_key() -> str:
    key = os.getenv("OPENAI_API_KEY") or os.getenv("AWS_BEARER_TOKEN_BEDROCK")
    if key:
        return key
    from aws_bedrock_token_generator import provide_token

    return provide_token(region=REGION)


def extract_html(text: str) -> str:
    """Strip any stray prose or ``` fences around the HTML document."""
    match = re.search(r"<!DOCTYPE html>.*</html>", text, re.S | re.I)
    if not match:
        raise ValueError("no complete <!DOCTYPE html> ... </html> document in output")
    return match.group(0)


def main() -> None:
    out_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "transformer_explainer.html")
    client = OpenAI(
        base_url=f"https://bedrock-runtime.{REGION}.amazonaws.com/openai/v1",
        api_key=_api_key(),
        timeout=1800,
    )
    print(f"# model={MODEL_ID} region={REGION} effort={EFFORT} max_output={MAX_OUTPUT}")

    # Stream so a long generation is not cut by an idle read timeout.
    start, first, parts, usage = time.time(), None, [], None
    stream = client.chat.completions.create(
        model=MODEL_ID,
        messages=[
            {"role": "system", "content": "You are a senior front-end engineer and "
             "science-video animator. Output only the requested file."},
            {"role": "user", "content": PROMPT},
        ],
        reasoning_effort=EFFORT,
        max_completion_tokens=MAX_OUTPUT,
        stream=True,
        stream_options={"include_usage": True},
    )
    finish = None
    for chunk in stream:
        if chunk.usage:
            usage = chunk.usage
        if chunk.choices:
            choice = chunk.choices[0]
            if choice.delta.content:
                if first is None:
                    first = time.time() - start
                parts.append(choice.delta.content)
                print(".", end="", flush=True)
            if choice.finish_reason:
                finish = choice.finish_reason
    elapsed = time.time() - start
    text = "".join(parts)
    print(f"\n# finish={finish} first_token={first or 0:.1f}s total={elapsed:.1f}s")
    print(f"# usage: {usage}")

    html = extract_html(text)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"# wrote {out_path} ({len(html):,} chars)")


if __name__ == "__main__":
    main()
