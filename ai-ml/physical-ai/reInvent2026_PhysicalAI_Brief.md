# re:Invent 2026 Physical AI 进展 Brief

来源：AWS 官方博客《Physical AI at AWS re:Invent 2026: the recap》（2026-12-08）
https://aws.amazon.com/blogs/physical-ai/physical-ai-at-aws-reinvent-2026-the-recap/

整理日期：2026-12-09

## 一句话结论

re:Invent 2026（11/30–12/4，拉斯维加斯）没有专门发布 Physical AI 托管服务。进展集中在四块：算力、与 NVIDIA 合作的开源工具链、客户案例，以及“用 Agent 指挥机器”时的管控能力。

## 1. 模型层：世界模型与机器人基础模型

- **Odyssey-3 世界模型**（12/3 技术创新主题演讲）：同一个模型已用于机械臂、人形机器人（与 Flexion 合作）和印度真实道路驾驶；驾驶场景只用了 1 名研究员和 25 小时数据。在 Trainium3 上训练，重负载部分达到芯片峰值性能的 85% 以上，每美元性能提升 3.5 倍；近两个月已授权给 10 多家 Physical AI 公司。
- **FAR-1**：Amazon FAR 团队的 620 亿参数机器人原生基础模型。属于 Amazon 内部研究，不是 re:Invent 发布，是否对外开放未定。
- **NVIDIA Nemotron 3.5 Super VL**：已上 SageMaker JumpStart，可用于机器人视频描述与检索。
- **Amazon Ergo**：开源权重模型，Bedrock 定价为每百万 token 输入 1 美元、输出 3 美元，适合机器人上层的任务规划、写代码和工具调用。

## 2. 算力层

- **EC2 P7-VeraRubin UltraServer / P7-Rubin 正式可用**：算力分别是 P6e-GB300 的 2.3 倍、P6-B300 的 2.6 倍；P7-Rubin 主要面向强化学习后训练。目前仅美国区域（N. Virginia / Oregon），通过 Capacity Blocks for ML 获取。
- **Trn3SR 系统**已发布；**Trainium4** 算力为 Trainium3 的 10 倍、内存带宽 5 倍，预计 2027 年下半年量产。
- **SageMaker HyperPod Inference 支持 NVIDIA Dynamo**（11 月上线）：大型世界模型可拆到多台服务器推理。
- **Lambda Managed Instances 支持 GPU**：适合渲染合成相机画面等短时任务。
- AWS 计划未来两年再部署 **200 万块 NVIDIA GPU**，支持 Physical AI 规模化。

## 3. 工具链与数据层

- **AWS Physical AI Toolchain**（开源，2026 年 10 月上线）：把 AWS 服务与 NVIDIA Cosmos、Isaac、Jetson 串起来，覆盖仿真、训练到端侧部署。
- **S3 Tables PutRows**：机器人遥测数据可直接写入 Iceberg 表。
- **OpenSearch 万亿级向量检索**：可按语义搜索全部机器人数据片段（如“夹爪掉了箱子”）。
- **Glue 数据血缘**：可追溯每个模型和策略用了哪些训练数据。
- **Zilliz Vector Lakebase** 正式可用。
- **合成数据**：一次 VR 遥操作演示可扩展出最多 100 个视觉变体，每个 425 帧片段约 2.05 美元。

## 4. 用 Agent 指挥机器时的管控

- **Strands Box**：用策略限制 Agent 可调用的机器人工具和动作。只管 Agent 层，不能替代机器人自身的安全系统。
- **AWS Greenlight**（预览）：每个 Agent 动作执行前按规则检查。
- **IAM for agents**（预览）：给每个 Agent 单独身份，便于审计。
- **AWS AI Factories**：可在客户自有机房运行 Claude 和 OpenAI 模型，适合对数据存放地有严格要求的制造、能源客户。
- **AWS Credential Daemon**（预览）：机器人上的电脑不在磁盘留存 AWS 凭证。

## 5. 客户与合作伙伴案例

以下为 re:Invent 2026 上展示的 Physical AI 客户案例。

| 客户 | 亮点 |
| --- | --- |
| NEURA Robotics | 人形机器人公司，仿真与训练都在 AWS 上，CEO 主题演讲点名 |
| RLWRLD | 现场演示：机器人画面传到几百英里外的 AWS 数据中心，模型发回指令控制灵巧手完成物流任务 |
| DoorDash Dot | 配送机器人已完成约 5 万单；每次更新跑约 550 万场景回归测试，从 2 周缩短到约 2.5 天，每周发版 |
| Walt Disney Imagineering | Anzellans 机器人角色无人操控，快模型负责即时反应、大模型负责整体判断 |
| Fauna Robotics | Sprout 人形机器人按 Toolchain 流程开发，开箱几分钟即可行走 |
| Schneider Electric | 工厂自动化系统接入 Bedrock、SageMaker 和 Greengrass |
| Amazon Discovery Labs | 投入最多 1 亿美元，用 Lila Sciences 的 AI 和机器人实验室自动化实验 |
| 韩国厂商 | RLWRLD、Config、NC AI、ROAI 都把 2027 年重点定为落地部署 |

## 6. 项目与投入

- **Physical AI Fellowship 第 3 期**（AWS + NVIDIA + MassRobotics）：2027-01-29 截止申请，每家初创最多 20 万美元 AWS credits，并提供 AWS 和 NVIDIA 技术资源。
- **AWS Forward Deployed Engineering for Physical AI**：AWS 投入 10 亿美元派工程师进驻客户团队，单个项目约 45 天，目标是推进到生产。通过客户经理团队对接。

## 7. 推荐回看的会议

- **SUP201**：NEURA、1X、Highlanders 讲机器人行为的训练与仿真
- **SUP307**：Agility Robotics 在 SageMaker 上训练 Digit 人形机器人
- **IND345**：Amazon 如何给人形、四足、移动机器人和无人机分配推理任务
- **AIM2215**：世界模型在生产中的构建与部署

另有 **Best of AWS re:Invent** 线上直播：2026-12-15。

## 8. 需要注意的点

- P7 系列目前只在美国区域，其他区域需要与客户经理团队规划容量。
- Trainium4 要到 2027 年下半年才有。
- FAR-1 是 Amazon 内部研究，不能作为对外可用的产品介绍。
- Strands Box / Greenlight 只管控 Agent 层，客户仍需机器人本体的安全系统。
