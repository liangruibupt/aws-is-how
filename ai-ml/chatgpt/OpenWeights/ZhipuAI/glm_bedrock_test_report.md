# Z.ai GLM 5.x 在 Amazon Bedrock 上的测试（2026-12-06）

测试脚本：[glm_bedrock.py](glm_bedrock.py)。账号：两个内部账号，us-west-2。

## 一、GLM 5.x 在 Bedrock 的支持情况

| 模型 | 调用方式 | 上下文 / 最大输出 | reasoning_effort | 访问 |
| --- | --- | --- | --- | --- |
| GLM 5.4（2026-12-04 GA） | 仅 CRIS：`us.zai.glm-5.4` / `global.zai.glm-5.4`；仅 bedrock-runtime | 1M / 128K | `low` / `high` / `highest`（默认 highest，不能关） | 仅限 eligible customers |
| GLM 5.3（2026-10-05） | 仅 CRIS：`us.` / `global.zai.glm-5.3` | 1M / 128K | `low`/`medium`/`high`/`xhigh`/`max`（默认 max） | 仅限 eligible customers |
| GLM 5（2026-02-11） | 仅 in-Region：`zai.glm-5`；runtime 与 mantle | 200K / 128K | 不可配置 | 开放 |

GLM 5.4 要点（模型卡）：Loop Transformer，28 层 GLM-5 基座跑两轮，750B 参数；文本输入输出（不支持图片输入）；支持 Chat Completions / Responses / Converse / Invoke，显式和隐式提示缓存（每个缓存点至少 1,024 token），工具调用，结构化输出；不支持服务端工具（因此没有 Web Search）。价格（每百万 token）：Global $1.40 输入 / $4.40 输出，US 贵 10%。输出 token 按 10 倍计入配额。

## 二、实测：两个账号都调不通 GLM 5.4 和 5.3

| 模型 | 结果 |
| --- | --- |
| GLM 5.4（us./global.，us-east-1/2、us-west-2，Chat / Responses / Converse） | `400 The provided model identifier is invalid`：账号没有开通，需要 AWS 账户团队 |
| GLM 5.3（CRIS） | `429 Too many tokens`：CRIS 配额被设为 0（AWS 默认 1,000 万 TPM），与 Kimi K3/K3.1 情况相同 |
| GLM 5（runtime 和 mantle） | 可用，配额 1 亿 TPM |

`list-inference-profiles` 能看到 GLM 5.4 的配置文件，但 `get-inference-profile` 返回 not found，基础模型也不在模型列表里。Kiro 里也没有 GLM 5.4。所以下面的案例都用 **GLM 5** 跑，结果不代表 GLM 5.4。拿到权限后用同一脚本重跑：

```
BEDROCK_GLM_MODEL_ID=global.zai.glm-5.4 python glm_bedrock.py build video pelican
```

## 三、GLM 5 API 测试

| 测试 | 结果 |
| --- | --- |
| Chat Completions | 正常 |
| 流式 | 正常，约 84 token/s，首 token 约 1.7 s |
| 工具调用 | 正常，两次调用后给出最终答案 |
| Converse | 正常 |
| Responses API / 结构化输出 | `400 ... does not support the '/openai/v1/responses' API` |
| 显式提示缓存 | 无缓存命中（GLM 5 不支持，5.4 支持） |
| **并发** | 3 个长生成加 1 个流式请求同时发出时，服务端接受了连接，却 30 分钟没有输出任何数据，最后超时。同样的请求顺序执行时，每个 1–2 分钟完成 |

## 四、三个生成案例（GLM 5，一次生成）

| 案例 | 耗时 | 输出 token | 需要修复才能运行 | 规则验证 |
| --- | --- | --- | --- | --- |
| Transformer 讲解视频（与 Ergo 相同的提示词） | 130 s | 11,713 | 2 处：引号嵌套语法错误；`playing` 初值为 false，不会自动播放 | 9 个场景、90 秒、seek 无报错；但内容只占画面中央约 1/3，字幕约 12 px（要求 ≥26 px）；多头注意力的 Head 3 为空，总结只有 2 条（要求 3 条） |
| 鹈鹕骑自行车（与 Kimi 相同的提示词） | 53 s | 4,648 | 1 处：`seek()` 用了不存在的 `window.DURATION`，每帧都是 NaN | 镜头切换、持续蹬踏、前后轮同步、前轮跟随车把、身体晃动 ✓；**脚与踏板始终差 13 px** ✗；**车把公式多乘了 63，前视角里每秒左右抖几十次**，不是 S 形 ✗；前轮画成一个巨大的黑色椭圆 |
| 第一视角射击游戏 | 112 s | 10,987 | 0 处 | 真实键鼠：开始、WASD 移动、开火扣弹、R 换弹、隔墙不能击杀 ✓；raycasting 砖墙纹理、透视、HUD、小地图 ✓；但 `window.game.step()` 不推进射击冷却和敌人攻击（用的是 `Date.now()`），句柄驱动不了这部分逻辑 ✗；字段名不按提示词（如鹈鹕的 `hbar`/`fwhlDeg`） |

修复只做到"能运行、能录制"为止，模型的质量问题保留原样。

![GLM 5 Transformer 讲解视频联系表](media/glm5-transformer-sheet.png)
![GLM 5 鹈鹕：侧面与前视角](media/glm5-pelican-side-front.png)
![GLM 5 FPS：走廊视角](media/glm5-fps-corridor.png)

成品：[glm_transformer_explainer.html](glm_transformer_explainer.html)、[glm_pelican_bicycle.html](glm_pelican_bicycle.html)、[glm_fps_game.html](glm_fps_game.html)。

## 五、和 Ergo-1.0、Kimi K3 对比（同一提示词）

| 维度 | Amazon Ergo-1.0 | Kimi K3（经 Kiro） | GLM 5 |
| --- | --- | --- | --- |
| Transformer 视频生成耗时 | 543 s（含 7,915 推理 token） | — | 130 s（无推理） |
| Transformer 视频需修复处 | 2（语法错误） | — | 2（语法 + 不自动播放） |
| Transformer 画面 | 铺满画面，字幕清晰；有 4 处元素重叠（已手动调整布局） | — | 只占中央 1/3，字幕过小，内容缺项 |
| 鹈鹕：脚在踏板上 | — | ✓（距离 0） | ✗（13 px） |
| 鹈鹕：车把 S 形 | — | ✓（正负号换向 2 次） | ✗（抖动 303 次） |

结论：GLM 5 生成快，FPS 游戏一次生成就能玩，但指令遵循和运动学细节明显弱于 Ergo 和 Kimi K3。GLM 5.4 的定位正是游戏和视频制作，要评估它需要先拿到访问权限。
