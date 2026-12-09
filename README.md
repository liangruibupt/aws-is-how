# aws-is-how
- [aws-is-how](#aws-is-how)
  - [Learning and Support Resources](#learning-and-support-resources)
    - [常见故障排除及支持手册](#常见故障排除及支持手册)
    - [AWS Skill builder](#aws-skill-builder)
    - [freeCodeCamp](#freecodecamp)
    - [Introducing the AWS Product Lifecycle page and AWS service availability updates](#introducing-the-aws-product-lifecycle-page-and-aws-service-availability-updates)
  - [Architecture Design](#architecture-design)
  - [Hands-on Labs (自建实验)](#hands-on-labs-自建实验)
  - [AI/ML](#aiml)
    - [ML Study](#ml-study)
    - [SageMaker](#sagemaker)
    - [Jupyter Notebooks](#jupyter-notebooks)
    - [Computer Vision](#computer-vision)
    - [In-Database ML](#in-database-ml)
    - [ML Hardware](#ml-hardware)
    - [Robotics](#robotics)
    - [World Models](#world-models)
  - [GenAI](#genai)
    - [GenAI Overview](#genai-overview)
    - [Prompt Engineering](#prompt-engineering)
    - [LLM Models](#llm-models)
      - [LLM Foundation](#llm-foundation)
      - [Claude](#claude)
      - [OpenAI GPT](#openai-gpt)
      - [Llama](#llama)
      - [Nova](#nova)
      - [Deepseek](#deepseek)
      - [China Other LLMs](#china-other-llms)
      - [More Open-Source Model](#more-open-source-model)
      - [vLLM and Ollama](#vllm-and-ollama)
    - [Bedrock practice](#bedrock-practice)
    - [Video in GenAI](#video-in-genai)
    - [Audio in GenAI](#audio-in-genai)
    - [Image in GenAI](#image-in-genai)
    - [Scenario based GenAI](#scenario-based-genai)
    - [Knowledge Base](#knowledge-base)
      - [RAG - retrieval-augmented generation](#rag---retrieval-augmented-generation)
      - [LLM based KB](#llm-based-kb)
    - [Vector database](#vector-database)
    - [Deep Research](#deep-research)
    - [GenAI Business Application](#genai-business-application)
  - [Agentic AI](#agentic-ai)
    - [Agent Harness](#agent-harness)
      - [Agent Harness Engineering Overview](#agent-harness-engineering-overview)
      - [Agent Memory](#agent-memory)
      - [Prompt Caching](#prompt-caching)
      - [AWS Agentic AI基础设施实践经验系列](#aws-agentic-ai基础设施实践经验系列)
    - [Agent workflow and Framework](#agent-workflow-and-framework)
    - [Agent Technology](#agent-technology)
      - [Agent to Agent - A2A](#agent-to-agent---a2a)
      - [Computer use and browser use](#computer-use-and-browser-use)
      - [Agent Skill](#agent-skill)
      - [Agent Client Protocol (ACP)](#agent-client-protocol-acp)
      - [MCP](#mcp)
    - [RLHF](#rlhf)
    - [RSI](#rsi)
    - [Agent Infra](#agent-infra)
    - [Agent database](#agent-database)
    - [AI Coding](#ai-coding)
    - [Agent Harness Provider](#agent-harness-provider)
    - [OpenClaw](#openclaw)
    - [Digital Human Agent](#digital-human-agent)
  - [GPU and Acceleration Chips](#gpu-and-acceleration-chips)
    - [GPU 上线部署](#gpu-上线部署)
    - [G 系列 GPU](#g-系列-gpu)
    - [P 系列 GPU](#p-系列-gpu)
    - [GPU 性能](#gpu-性能)
      - [推理加速 Inference Accleration](#推理加速-inference-accleration)
    - [GPU 网络](#gpu-网络)
    - [GPU 虚拟化](#gpu-虚拟化)
    - [Trainium](#trainium)
  - [Cost](#cost)
    - [Cost analysis and pricing](#cost-analysis-and-pricing)
    - [Network cost](#network-cost)
    - [Tagging](#tagging)
    - [Sustainability](#sustainability)
  - [Computing](#computing)
    - [EC2](#ec2)
    - [HPC](#hpc)
  - [Analytics](#analytics)
    - [High Level Data Engineering and Data Analytics](#high-level-data-engineering-and-data-analytics)
    - [Data integration service: Glue](#data-integration-service-glue)
    - [Analysis: EMR](#analysis-emr)
    - [Data On EKS](#data-on-eks)
    - [Stream - Flink and Spark Streaming](#stream---flink-and-spark-streaming)
    - [Stream - Kinesis](#stream---kinesis)
    - [Stream - Kafka](#stream---kafka)
    - [Ad-hoc and Interactive query: Athena](#ad-hoc-and-interactive-query-athena)
    - [Data Warehouse: Redshift](#data-warehouse-redshift)
    - [Search and analytics: OpenSearch Service](#search-and-analytics-opensearch-service)
    - [Governance](#governance)
    - [BI](#bi)
    - [Open Table Formats - Delta Lake, Hudi, Iceberg](#open-table-formats---delta-lake-hudi-iceberg)
    - [Data Agent](#data-agent)
  - [IOT](#iot)
    - [IoT Core](#iot-core)
    - [IoT Timeseries](#iot-timeseries)
    - [OEE](#oee)
    - [IoT analytics](#iot-analytics)
    - [Edge](#edge)
    - [OTA](#ota)
    - [AIOT](#aiot)
  - [Security](#security)
    - [Security For AI and AI For Security](#security-for-ai-and-ai-for-security)
    - [Encryption](#encryption)
      - [KMS](#kms)
      - [Cryptography](#cryptography)
    - [Credential - Secret Manager](#credential---secret-manager)
    - [Certificate - Certificate Manager](#certificate---certificate-manager)
    - [Asset Management and Compliance](#asset-management-and-compliance)
    - [AuthN and AuthZ](#authn-and-authz)
    - [Sensitive Data](#sensitive-data)
    - [Threat detection - GuardDuty](#threat-detection---guardduty)
    - [WAF](#waf)
    - [Permission - IAM Policy, S3 Policy, RAM Policy](#permission---iam-policy-s3-policy-ram-policy)
    - [Multi accounts structure](#multi-accounts-structure)
    - [SIEM and SOC](#siem-and-soc)
    - [Vulnerability Assessment - Inspector and Alternative](#vulnerability-assessment---inspector-and-alternative)
  - [Network](#network)
    - [Test Performance/Latency](#test-performancelatency)
    - [VPC](#vpc)
    - [Keep private - VPC Endpoint and PrivateLink](#keep-private---vpc-endpoint-and-privatelink)
    - [NAT and proxy](#nat-and-proxy)
    - [Load balancers](#load-balancers)
    - [Cross data center and cloud Leasing Line - Direct Connect and VPN](#cross-data-center-and-cloud-leasing-line---direct-connect-and-vpn)
    - [Cross border transfer](#cross-border-transfer)
    - [Cross accounts and Cross VPCs - TGW](#cross-accounts-and-cross-vpcs---tgw)
    - [Acceleration network](#acceleration-network)
    - [Network Security](#network-security)
    - [DNS](#dns)
      - [Route 53](#route-53)
      - [HTTPDNS](#httpdns)
  - [Serverless](#serverless)
    - [Serverless Workshop](#serverless-workshop)
    - [Function as Service - Lambda](#function-as-service---lambda)
    - [API Gateway](#api-gateway)
    - [Step function](#step-function)
    - [Build the serverless - SAM, Chalice, Serverless framework, CDK](#build-the-serverless---sam-chalice-serverless-framework-cdk)
    - [Serverless with AI/ML](#serverless-with-aiml)
  - [Migration](#migration)
    - [Active Directory](#active-directory)
    - [Database](#database)
    - [Data migration tool - DMS](#data-migration-tool---dms)
    - [Data migration tool - 3rd party tool](#data-migration-tool---3rd-party-tool)
    - [Cross Cloud Migration](#cross-cloud-migration)
    - [File migration](#file-migration)
    - [VMware migration](#vmware-migration)
  - [Modernization](#modernization)
    - [Database Modernization](#database-modernization)
    - [Code Transformation](#code-transformation)
    - [Journey to Adopt Cloud-Native Architecture](#journey-to-adopt-cloud-native-architecture)
  - [Storage](#storage)
    - [S3 cross region or cross cloud OSS](#s3-cross-region-or-cross-cloud-oss)
    - [S3 security and data protection](#s3-security-and-data-protection)
    - [S3 storage management](#s3-storage-management)
    - [S3 object access](#s3-object-access)
    - [S3 updates](#s3-updates)
    - [EBS](#ebs)
    - [Storage Gateway](#storage-gateway)
    - [EFS and FSx or other shared file system](#efs-and-fsx-or-other-shared-file-system)
  - [Database](#database-1)
    - [RDS](#rds)
      - [RDS usage](#rds-usage)
      - [RDS HA/DR, cross region, replication and backup](#rds-hadr-cross-region-replication-and-backup)
      - [RDS upgrade](#rds-upgrade)
      - [RDS Security](#rds-security)
      - [RDS Performance](#rds-performance)
    - [Graph Database](#graph-database)
    - [ElastiCache](#elasticache)
    - [Key-Value and Document](#key-value-and-document)
      - [DynamoDB](#dynamodb)
      - [MongoDB and DocumentDB](#mongodb-and-documentdb)
    - [Time series](#time-series)
  - [Container](#container)
    - [EKS](#eks)
      - [EKS networking](#eks-networking)
      - [EKS practice](#eks-practice)
      - [DevOps on EKS](#devops-on-eks)
      - [EKS Performance](#eks-performance)
    - [ECS](#ecs)
    - [Fargate](#fargate)
    - [Istio, Envoy, App Mesh, Service discovery](#istio-envoy-app-mesh-service-discovery)
    - [ECR](#ecr)
  - [DevOps](#devops)
    - [Management](#management)
    - [Systems Manager](#systems-manager)
    - [CI/CD](#cicd)
      - [Serverless CICD](#serverless-cicd)
      - [Container CICD](#container-cicd)
    - [Monitoring and Tracing](#monitoring-and-tracing)
    - [Logging](#logging)
    - [Change configuration](#change-configuration)
    - [Developer](#developer)
    - [Infra as Code](#infra-as-code)
  - [Integration](#integration)
    - [Queue, notification](#queue-notification)
    - [Call Center](#call-center)
    - [MQ](#mq)
    - [Email](#email)
  - [Media](#media)
    - [Video on Demand](#video-on-demand)
    - [Video Streaming](#video-streaming)
  - [Mobile](#mobile)
    - [Mobile app development](#mobile-app-development)
    - [GraphQL - AppSync](#graphql---appsync)
  - [Business continuity](#business-continuity)
    - [Backup](#backup)
    - [DR](#dr)
    - [Resilience](#resilience)
  - [Game](#game)
    - [GameLift](#gamelift)
  - [SAP](#sap)
    - [HA/DR](#hadr)
  - [Office and business application](#office-and-business-application)
    - [Workspaces - VDI](#workspaces---vdi)
    - [AI in the office](#ai-in-the-office)
  - [Metaverse](#metaverse)
  - [Automotive](#automotive)
  - [HealthCare and Life Science](#healthcare-and-life-science)
  - [Retail and ECommerce](#retail-and-ecommerce)
    - [快时尚电商行业智能体设计思路与应用实践](#快时尚电商行业智能体设计思路与应用实践)
    - [E-Commerce 选品和设计](#e-commerce-选品和设计)
    - [Amazon Global Selling](#amazon-global-selling)
    - [导购和客服](#导购和客服)
    - [GEO 生成式引擎优化](#geo-生成式引擎优化)
    - [物流和供应链](#物流和供应链)
  - [FSI](#fsi)
    - [Banking \& Online Banking](#banking--online-banking)
    - [Quant Trading](#quant-trading)
    - [Payment](#payment)
    - [Insurance](#insurance)
    - [FinTech Executive Workshop](#fintech-executive-workshop)
  - [Hospitality](#hospitality)

## Learning and Support Resources
### [常见故障排除及支持手册](https://amazonaws-china.com/cn/premiumsupport/knowledge-center/?nc1=h_ls&from=timeline&isappinstalled=0)
  - [Summary of the Amazon DynamoDB Service Disruption in Northern Virginia (US-EAST-1) Region](https://aws.amazon.com/cn/message/101925/)

### [AWS Skill builder](https://explore.skillbuilder.aws/learn/course/11458/play/42651/play-cloud-quest-cloud-practitioner)

### [freeCodeCamp](https://github.com/freeCodeCamp/freeCodeCamp)

### [Introducing the AWS Product Lifecycle page and AWS service availability updates](https://aws.amazon.com/blogs/aws/introducing-the-aws-product-lifecycle-page-and-aws-service-availability-updates/)

## Architecture Design
- [Building hexagonal architectures on AWS](https://docs.aws.amazon.com/prescriptive-guidance/latest/hexagonal-architectures/welcome.html)
- [Service Screener is a tool that runs automated checks on AWS environments and provides recommendations based on AWS and community best practices](https://github.com/aws-samples/service-screener-v2)
  
## Hands-on Labs (自建实验)

本人与 Kiro Crew, Codex, Claude Code 等 Coding agent 一起动手完成、验证过的端到端实验（均含可复现资产 / IaC / 实测记录）：

- **[Lambda MicroVMs Lab](https://github.com/liangruibupt/lambda-microvm-lab)** — AWS Lambda MicroVMs（Firecracker 隔离的 serverless，2026-06 GA）动手实验。单 Flask MicroVM 生命周期（create-image → run → connect → suspend/resume，验证快照状态存活）+ 多租户 aws-sample 端到端部署；实测记录、连接契约（443 + `X-aws-proxy-auth` + `X-aws-proxy-port`）、跨代状态丢失的 mount-namespace 根因分析，findings 已回报 aws-samples 上游 issue。
- **[Lambda Web Functions Lab](lambda/runtimes-web/lambda-web-functions-lab/README.md)** — AWS Lambda Web Functions（2026-10 发布，标准 Node.js HTTP Server 原样上 Lambda，单环境多并发 + 按活跃 CPU 计费）深度调
研与实测：规格/时长/`/tmp`/共享存储/是否需要 ALB/CloudFront OAC 集成逐条拆解，Event Functions vs Web Functions vs MicroVMs 对比表；一个无 adapter 的 Express 应用 + 压测脚本，实测爬坡 400 并发仅用 9 个环境、冷突发 429、worker_threads 用满 2 vCPU、300 MB 流式上下行、Bedrock SSE、revision 90/10 灰度、rateLimit、MultiRegion/PerRegion、CloudFront + OAC + IamAuth，以及基于 CloudWatch 的账单估算（全
套实验 ≈ $0.02）。
- **[DuckDB Scenarios Explorer](https://github.com/liangruibupt/duckdb-scenarios-explorer)** — DuckDB 7 个场景（NYC 出租车分析、httpfs/S3 远程 Parquet、CSV→Parquet ETL、NL→DuckDB Chat BI、Pandas 零拷贝、日志分析、多 agent AgentCore 设计），spec 驱动 + 34 用例 pytest + CI；场景 04+07 真实部署到 Bedrock AgentCore Runtime（embedded DuckDB 读 S3 hive-partitioned Parquet）验证后清零。
  - [Data Agent on DuckDB](https://github.com/aws-samples/sample-data-agent-on-duckdb)
- **[db9 × AgentCore Demo](https://github.com/liangruibupt/db9-agentcore-demo)** — 调研 [db9.ai](https://db9.ai/)（PingCAP 团队面向 AI Agent 的闭源 Serverless Postgres：Rust SQL 引擎 + TiKV，库内可 SQL 查询的文件系统 fs9、内置 `embedding()` / HNSW / `CHUNK_TEXT`、秒级建库、表+文件整体分支），并与 Aurora / DynamoDB / Neon / Turso 等对比。Strands Agents + Bedrock Claude Sonnet 4.6 的多店 SaaS 客服 Copilot（每家店一个 db9 库，知识库 / 记忆 / 订单 / JSONL 轨迹同库），01–05 基础能力（一条 SQL 完成 RAG 入库、跨会话记忆、分支沙箱、每租户一库、自带 Titan v2 向量）+ 深挖场景：07 帮用户生成应用的 Agent 平台（每应用一库、分支迁移 + 向后兼容门禁）、08 τ-bench 式 Agent 评测 / RL 环境（每任务一库、LLM 顾客模拟、SQL 打分，8/8）。boto3 直接部署到 Bedrock AgentCore Runtime，端到端集成测试 22/22 后全部拆除；README 附「db9 真正不可替代的场景」分析与 AWS 原生方案对照。
- **[COD-Commerce Agent](https://github.com/liangruibupt/cod-agent-commerce)** — COD（Cash on Delivery / 货到付款）单页电商的对话式购物 agent：Bedrock AgentCore Runtime 编排（Luna→Claude→规则链 + 工具）、三层记忆（短期事件 / Aurora 确认偏好 / AgentCore USER_PREFERENCE 推断层）、Aurora Serverless v2 + pgvector、S3+CloudFront 单页前端；含 VPC/Aurora terraform、E2E 测试 + CI 与完整实验日志。
- **[StudyLens on ECS Fargate + EFS + ALB + CloudFront](devops/studylens-fargate-bedrock/)** — 把有状态 npm 应用部署为免运维、低成本、手机/iPad 可访问的服务；容器内 adapter 将 OpenAI 兼容调用转成 Bedrock Converse（`us.openai.gpt-5.6-luna`，凭 task role 免密钥），CloudFront 提供免域名可信 HTTPS。含完整 Terraform IaC、架构说明与部署/运维/拆除文档。
- **[AWS Agent Registry Hands-on Lab](ai-ml/chatgpt/agent/agent_registry/)** — AWS Agent Registry（Amazon Bedrock AgentCore 能力，2026-08-31 GA）动手实验：对**真实 API** 跑通完整生命周期（create → publish → submit → approve/reject → 语义搜索 → teardown 清零）。含 6 个编号脚本 + 一键 `end_to_end.py` + 自包含可视化 SPA（Publisher/Curator/Consumer 三列 + 状态机 + 治理前后对比）。实测记录并纠正了两个 API 契约坑：治理面用 client `agent-registry-control`，发现面必须用 GA 的 `agent-registry` client + `search_discoverable_registry_records`（旧 preview 的 `bedrock-agentcore` namespace 会对 GA registry 报 404）；`UpdateRegistryRecordStatus` 强制要求 `statusReason`。被 Curator 拒绝的记录对 Consumer 搜索不可见——治理价值的核心演示。
- **[Beyond Text · Frontier Model Showcase](https://github.com/liangruibupt/beyond-text-frontier-model-showcase)** — 用前沿模型（Claude Opus 5.5 / GPT-6 Astra / Claude Fable 5）做文字以外的东西：网页动画（临《兰亭集序》逐笔书写）、实时 3D（Three.js / WebGL 2 大力神合体、中国古建筑）、商品视频工厂（香水、年度购物报告、液态玻璃主题，GLSL + Canvas 2D + Web Audio 配乐 + Kokoro 配音，Node + Playwright + ffmpeg 按比例 / 语言 / 长度 / 活动批量出片，EC2 g5 GPU 实测出片）、原画动画（清明上河图）与课堂演示（太阳系）。
  - [video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft)
- **[Jev Lab · TypeSafe Jev 可视化案例](https://github.com/liangruibupt/jev-interest-cases)** — TypeSafe **Jev**（只回答类型化问题 Choice / Score / Noul，~100ms 返回校准概率）的学习路径与可运行 Web 应用：13 个场景（原语实验室、工单分流、一致性与校准对比、护栏 + 模型路由、引用核验、RAG 守门、智能家居 function calling，以及教育 / 医疗 / 金融 / 能源行业判断、语义音乐盒），每个场景展示原始问题、概率、延迟与费用，并与 Claude（Bedrock）做成本基线对比；实测判断步骤便宜 50–635×，端到端省 29–87%。CDK 部署为 CloudFront → S3（OAC）+ API Gateway → Lambda（Hono）。在线：https://dsctx8euz6le2.cloudfront.net/ （需登录）
- **[Exam Question Bank · 考试题集](https://github.com/liangruibupt/exam-question-bank)**（private repo）— 给中小学生用的各学科题库 Web 应用（iPad / iPhone Safari PWA）：拍照录入 → Claude 识别公式与分类 → AI 老师讲解并点评解答 → 自然语言搜题 → 易错点分析 + 巩固练习（联网搜题 + AI 出题 + 旧错题）→ 拍照作答 AI 批改 → 错题导出 Word（原生可编辑公式）/ 打印。全 Serverless CDK：CloudFront + S3（OAC）+ Lambda Function URL（IAM + OAC 签名）+ Cognito 登录 + DynamoDB + Bedrock（Opus 5.5 / Sonnet 5 / Cohere embed-v4），SSE 流式与断线恢复、每日调用上限。
- **[Mechanical Atelier · Blender Metro Demo](https://github.com/liangruibupt/blender-metro-demo)** — Blender 脚本化建模 + Three.js 交互浏览的两个机械设计研究：原创岛式站台与 M01 单节地铁（站台 / 乘客 / 司机视角漫游、开关门动画、Cycles 渲染、80 秒分镜预览 MP4），以及 G1 风格擎天柱（机器人与卡车共用一套关节网格的变形研究）；含可复现构建脚本、`.blend` 交付物、部署校验与 QA 记录。
- **[SimStock 锦标赛 · Agent Swarm 交易记录](https://github.com/liangruibupt/simstock-tournament)**（private repo）— 在加密货币模拟交易锦标赛中用「主 agent 调度 + 6 个长期运行子 agent」的 swarm 自动交易一小时：情报汇总、事件驱动交易、按主持人公告秒级下二元期权、猜价与对冲机器人，共享 5 次/秒限速预算；成绩 +77.06%，538 人中第 6 名。含机器人代码、运行日志、完整复盘与可复用的多 agent 协作手册。
- **[家庭储能能源管理平台](https://github.com/liangruibupt/household-storage-em-sim)** — Next.js 14（App Router）+ TypeScript strict 的户储管理应用：设备在线监控、账户管理、当日 / 7 天充放电图表（Recharts）、基于电价的自动充放电与买卖电策略；`IDataProvider` 抽象让 Mock 数据源可无缝替换为真实设备 API，Vitest + fast-check 属性测试。
- **[Subway Awesome Game](https://github.com/liangruibupt/subway-awsome-game)** — 网页地铁建造游戏：蓝图风格网格拖拽铺轨、设站（支持中文站名）、2.5D 车间组装最多 8 节列车并自定义涂装，运行模拟显示客流 / 准点率 / 满载率，沙盒 + 挑战关卡；PixiJS（WebGL 2D）+ React + zustand + Vite，S3 + CloudFront 部署。在线：https://d1tmob3bfp3y6g.cloudfront.net/ （需登录）
- **[AWS Spot Advisor Agent](https://github.com/liangruibupt/aws-spot-advisor-agent)** — 用 Bedrock AgentCore（浏览器工具抓取）+ Strands Agent 分析 p5en.48xlarge / p5.48xlarge 的 Spot 价格，按中断率（<5%）过滤并推荐最划算的 3 个 Region，带缓存与数据新鲜度校验；Kiro spec 驱动开发。
- **[HTML to PPTX Converter](https://github.com/liangruibupt/html-to-pptx-converter)** — 由 Amazon Kiro 设计并实现的 HTML → PowerPoint 转换服务：事件驱动的转换编排（解析 → 处理 → 生成 → 收尾）、实时进度、取消与错误恢复、REST API，Vitest + Playwright 测试。
- **[数学之美 · Math Visualizations](https://github.com/liangruibupt/math-visualizations)** — 33 个可交互的数学网页（单文件 HTML，无需构建），分贝壳、分形、图案、运动与波、几何与拓扑、数论、概率、计算八类：Raup 贝壳、Mandelbrot / Julia、图灵斑图、Lorenz 吸引子、傅里叶本轮、三体 8 字轨道、Penrose 镶嵌、Hopf 纤维化、Ulam 素数螺旋、Galton 板、渗流、生命游戏、沙堆模型，以及 Schwarzschild 黑洞（WebGL 逐像素积分光线：影子、吸积盘、光子环；有效势与近点进动）。每页把实测值和理论值或独立脚本对照（如 Feigenbaum δ = 4.66920、黑洞影子 3√3 M），URL 参数全部校验并限幅。在线：https://d1l52j62naj1mh.cloudfront.net/ （需登录）
- **[AI for Security · Security for AI](https://github.com/liangruibupt/ai4security-security4ai)** — AI 时代安全实践笔记，两条主线。ai4security：深读 [aws-samples/sample-security-radar](https://github.com/aws-samples/sample-security-radar) 源码（架构与工程护栏、代码判定与大模型约束、AWS Continuum + WAF 边缘缓解），并推演 PHP2Shell 从情报到定位、补丁和 WAF 规则。security4ai：LiteLLM 2026 漏洞链与 AI 网关加固清单，MCP / Agent 信任边界与 12 类威胁（对照 OWASP LLM Top 10 2025）。附可复用设计模式、上线前检查清单和源码引用校验脚本。
- **[Agentic RL 互动学习课程](https://github.com/liangruibupt/agentic-rl-learning)** — 12 课纯静态交互 HTML，从“把 LLM 看成策略”、RL 与后训练的关系、GRPO 入门，到奖励设计（含在 Bedrock 上实跑的 LLM 评审校准）、多轮训练关键技术、PPO / GRPO / DAPO / GSPO 等算法家族、同步与异步 rollout 的系统架构、前沿玩家、客户自建路线与成本估算。第 10 课设计了 AgentCore Runtime + SageMaker AI 多轮 RL（GRPO + LoRA，Qwen 3.6 27B）+ Bedrock 的可复现实验；第 11 课是 Bedrock RFT 单轮 RL 实操（脚本尚未在真实账号上跑过）。在线：https://liangruibupt.github.io/agentic-rl-learning/
- **[Explainer Video Platform · 讲解视频平台](https://github.com/liangruibupt/explainer_video_platform)** — 一句话做原理讲解视频：Opus 5.5 写分镜和 Canvas 绘制代码逐帧出画面，Polly 旁白（处理多音字、英文词和缩写读法）、Whisper 逐字字幕、音效与人声出现时自动压低的背景音乐，FFmpeg 合成 MP4；可选 Remotion 动效卡（[video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) 镜头配方）+ Opus 版面检查、动效编辑器和局部重配音。生成模块在平台自启停的 EC2 GPU 上跑 Qwen-Image 2.1、MiniMax H3、YuE2 和 InfiniteTalk 数字人（Spot 优先，闲置 15 分钟终止）；节点式工作流带缓存和人工审核，用户反馈按聚类累计后自动起草 skill 修改并开 PR，人工合并才生效。
- **[REA × 原生游戏二进制对照实验](https://github.com/liangruibupt/rea-pvz-experiment)** — 预注册的对照实验：只给 AI agent（GPT-5.6 Sol）一个 strip 过的 C++ 游戏二进制（Plants-Vs-Zombies 同人实现的 Level 4，源码封存），让它写出逐帧复现游戏状态的 Python 模拟器和带证据的规则文档。4 组 × 3 次重复：仅文档 / 加二进制与 trace oracle / 再加 REA + Ghidra / 再加 AI-DLC。结论：这套设置下 REA 没有带来提升，隐藏场景得分中位数 0.68–0.72，没有一组胜过仅文档组；README 列出了让这个负面结论不够干净的实验缺陷。
- **[REA Capability Demos](https://github.com/liangruibupt/rea-capability-demo)**（private repo）— REA 6.7.0 的两条可复现 demo：从 Electron 发布包（ASAR）恢复自写样本里的客户端 key、secret 和 HMAC 签名协议，两条请求 6/6 个 header 逐字节匹配；不看源码拆解开源番茄钟 Pomotroid v0.13.0 的计时状态机并 clean-room 复刻，再打开原作者源码评分，8/8 命中。附 88 秒中文讲解视频。
- **[OSS Image Models Lab](https://github.com/liangruibupt/oss-image-models-lab)** — 在按需启停的 g6e.xlarge（L40S 48 GB）上评测开源生图模型：Qwen-Image 2.1 与 Z-Image 同 prompt、同 seed 的 8 场景 64 张横向对比（L40S 实测约 6.4 s/张 vs 13.3 s/张，附许可证与选型表），以及 Hi3D v1.0 图像 → 3D 几何细化（48 GB 的 L40S 即可跑满 1536³，峰值显存约 15 GB，不需要官方建议的 96 GB）。ComfyUI 一键安装和 launch → gen → teardown 脚本，一次会话约 $2–4。
- **[Remote Agent Runner](https://github.com/liangruibupt/remote-agent-runner)**（private repo）— 在 EC2 上跑持久化的 Codex / Claude Code 任务：Mac 经 IAM 认证的 Lambda 提交任务后即可断开，DynamoDB 存状态与租约、SQS 唤醒 systemd worker（2 个槽，每个任务一个资源受限的 Docker 容器），产物和日志进私有 S3 并给 15 分钟下载链接；MCP 工具和 Slack 机器人在手机上查状态、取消、取产物。没有公网端口和入站 SSH，运维走 SSM。v0.1 是实现起点，含 CloudFormation 和本地测试路径。
- **[Hermes Daily Digest Skills · 每日情报摘要](ai-ml/chatgpt/agent/hermes_skills/)** — 两个在 [Hermes Agent](https://hermes-agent.nousresearch.com/docs) 上每天定时运行的 skill：**AWS What's New 每日中文摘要**（官方 RSS 去重，每条「解决的问题 / 具体功能 / 客户收益」三句，no_agent cron 直连 Bedrock Runtime 每批 4 条生成）与 **模型厂商 Research & Practice 每日中文摘要**（OpenAI、Anthropic、Google、DeepSeek、Kimi、Z.ai、Qwen、Seed 八家一方原文；agent 只采集并核实原文日期，finalizer 每批 2 篇调 Bedrock 生成摘要并渲染）。SES 发信、飞书文档自动轮转或按月归档并回读校验；只有邮件拿到 MessageId、飞书回读校验通过后才提交状态。附八家官方入口的日期陷阱清单（如 sitemap lastmod、RSS 滞后、JS shell、Qwen 空壳页），以及为什么要「模型只写摘要、脚本负责整份报告」来解决输出截断。
- **[Use-Case Hub · AI Agent 用例复现馆](https://github.com/liangruibupt/usecase-gallery)** — 把公开发表的 AI agent 用例（来自 AutoClaw 博客）用通用模型（默认 Amazon Bedrock 上的 Claude，也可用 OpenAI API 的 GPT）按原提示词逐条复现，共 56 个：菜单设计、合同包、成绩与考勤汇总、供应商比价、风控试点、回测复核、广告素材、落地页、3D 网页、HTML 小游戏等。每个用例保留真实产出和完整对话，可与原文对照；在线浏览：[liangruibupt.github.io/usecase-gallery](https://liangruibupt.github.io/usecase-gallery/)。红线：只读公开博客，不下载、不安装任何厂商 agent，所有输出都由模型经 `python -m hub.run` 生成。
- **[OSS LLM Models Lab](https://github.com/liangruibupt/oss-llm-models-lab)**（private repo）— [OSS Image Models Lab](https://github.com/liangruibupt/oss-image-models-lab) 的 LLM 姊妹仓库：开源权重 LLM 在 SGLang、vLLM、TrnRT（Trainium2）、vLLM-Omni、DeepInfer 五个推理框架里的支持矩阵（12 个模型，每格带来源链接）、AWS 上的官方启动命令与示例请求、已公布性能数据汇总，以及统一压测工具。目前实测的是 Qwen3.8-27B-FP8 在 g6e.xlarge 上的 vLLM vs SGLang，和 Amazon Ergo 在 Bedrock 上的托管推理；其余行为调研数字，并附逐行的实测计划与成本。
- **[Apache Iceberg on AWS](https://github.com/liangruibupt/iceberg-on-aws)** — 中英双语的 S3 Tables 笔记、成本模型和可复现压测：每一项计费的 us-east-1 单价与 usage type，以及按单价推算的 compaction 成本模型（1 TB、1 MB 小文件，S3 Tables 侧约 -50%，约 5 天回本）。在 100 GB 数据上用 Spark 小文件写入、Athena / DuckDB / EMR Serverless 同题对比实测：compaction 让全表扫描与聚合在三个引擎上快 19–88%，但按时间过滤的查询在所有引擎上都变慢（binpack 打乱了 min/max 剪枝，需要为过滤列设排序）；同等算力下 DuckDB 比 EMR 快 2.4–5.4 倍；并发 10 时只有 Athena 延迟基本不变；compaction 只在按时长计费的引擎上省钱。纠正了第一版模型对每文件 GET 次数的假设（实测约 257 次，而非 65 次）。
- **[Supabase Lab](https://github.com/liangruibupt/supabase-lab)** — Supabase 研究与实测：概览（托管版只在 AWS，最大的坑是 RLS 没开）、与 AWS 自建方案对比（约 10 万 MAU 月费约 $151 vs $793+，差距主要来自 Cognito 按 MAU 计费）、与 TiDB 对比，以及一套「Agent Ready Database」30 分制评分，覆盖 Supabase、Neon、TiDB Cloud、Aurora、PlanetScale、PolarDB、OceanBase。在真实云项目上做了 RLS 安全基线、MCP + 提示注入（12 次运行均未被注入成功，但只读令牌仍能读出敏感表）、中文 RAG 对比（Supabase vs TiDB Starter，10,000 段落）、冷启动与连接池等实验，并有一个开源项目情报 Agent 场景（AgentCore harness + TiDB + Supabase）。
- **[FPS Web Game · AI 编码流水线实验](https://github.com/liangruibupt/fps-web-game)**（private repo）— 用 AI 编码流水线做一个浏览器第一人称射击游戏：本地 Kiro Crew 当 lead，把需求拆成 GitHub Issue；远程 Kiro Crew（wukong、hermes）按标签领任务、写代码、跑验证、留证据并提 PR，lead 审证据后合并或打回。游戏侧已有第一人称场地、三种武器（手枪、步枪、霰弹枪）、三个场景（城市、沙漠、空间站）、巡逻追击的普通与精英敌人（第 5 关有 boss）、关卡解锁与排行榜；每个任务的证据归档，`npm run verify` 一条命令跑 lint、类型检查、单测、构建和 Playwright e2e，纯静态部署。
- **[AI Coding Pipeline](https://github.com/liangruibupt/ai-coding-pipeline)**（private repo）— 从 FPS Web Game 里抽出来的通用流水线：给 lead agent 任意 GitHub 仓库地址和一条需求，它拆成 issue、派给远程 worker agent、盯仓库、审每个 PR 的验证证据，再合并或打回。按仓库的设置放在目标仓库的 `.pipeline/config.yml`（由引导 PR 写入），协议（GitHub 标签、证据、合并规则）与调度逻辑不绑定具体 harness，每个 harness（Kiro Crew、Claude Code、Codex、Copilot）只需一个启动单次 agent 回合的薄适配层。含设计文档、变更记录与 worker 入驻指南。
- **[Cinematic 3D Site · 电影感 3D 滚动叙事网站生成器](https://github.com/liangruibupt/cinematic-3d-site)** — 从 [Explainer Video Platform](https://github.com/liangruibupt/explainer_video_platform) 拆出的独立项目：一个主题加可选的 3D 模型（Sketchfab CC 模型、素材库或自带 GLB，也可不用模型），生成滚动叙事的电影感静态网站。Opus 5.5 规划每节的镜头与文案（数字带出处），多个 sub-agent 并行写各节并截图自查，再统一检查、评估（JS 错误、空白画面、大小、三角形与 draw call 预算、许可证）并生成许可证页；模型自动减面压缩，Sketchfab 许可证在部署前核对（NC / ND 拒绝）。6 个风格预置，可套用 VibeFather 或 awesome-design-md 的 DESIGN.md；可选录屏 MP4 与一键部署 S3 + CloudFront。三个验收用例（展示、叙事、品牌）各约 10–17 分钟、$3.4–4.7。

## AI/ML

### ML Study
[ML入门的知识，以及ML项目中的一些经验总结分享](https://github.com/yuhuiaws/ML-study)

### SageMaker

- [SageMaker-Workshop](ai-ml/SageMaker/SageMaker-Workshop.md)
- [SageMaker Learning Series](ai-ml/SageMaker/SageMaker-Learning.md)
- [SageMaker Notebook]
  - [Install External Libraries and Kernels in SageMaker Notebook Instances](https://docs.aws.amazon.com/sagemaker/latest/dg/nbi-add-external.html)
  - [CloudFormation to launch SageMaker Notebook on Glue Dev Endpoint](https://github.com/aws-samples/aws-glue-samples/blob/master/utilities/sagemaker_notebook_automation/glue_sagemaker_notebook_cn.yaml)
  - [Invoke SageMaker Notebook via Event](ai-ml/SageMaker/Invoke_SageMaker_Notebook_via_event.md)
    - [Lambda-Trigger-SageMaker-Notebook](ai-ml/SageMaker/Lambda-Trigger-SageMaker-Notebook.md)
    - [Scheduling Jupyter notebooks on SageMaker ephemeral instances](https://aws.amazon.com/blogs/machine-learning/scheduling-jupyter-notebooks-on-sagemaker-ephemeral-instances/)
- [SageMaker training job and HyperPod]
  - [SageMaker input mode: pipe mode and file mode](https://aws.amazon.com/blogs/machine-learning/using-pipe-input-mode-for-amazon-sagemaker-algorithms/)
  - [Save costs by automatically shutting down idle resources within Amazon SageMaker Studio](https://aws.amazon.com/blogs/machine-learning/save-costs-by-automatically-shutting-down-idle-resources-within-amazon-sagemaker-studio/)
  - [SageMaker Neo supported devices edge devices](https://docs.aws.amazon.com/zh_cn/sagemaker/latest/dg/neo-supported-devices-edge-devices.html)
  - [SageMaker-HyperPod-InstantStart](ai-ml/SageMaker/SageMaker-HyperPod-InstantStart.md)
  - [Amazon SageMaker HyperPod introduces Amazon EKS support](https://aws.amazon.com/blogs/aws/amazon-sagemaker-hyperpod-introduces-amazon-eks-support/)
  - [Amazon EKS support in Amazon SageMaker HyperPod](https://aws.amazon.com/blogs/machine-learning/introducing-amazon-eks-support-in-amazon-sagemaker-hyperpod/)
  - [Hyperpod Troubleshooting Guide](https://awslabs.github.io/ai-on-sagemaker-hyperpod/docs/common/troubleshooting-guide)
    - [HyperPod InstantStart 方案， 提供 UI 界面和业界主流训练推理框架集成,Buyer客户可以最大程度避免直接与 EKS 交互](https://amzn-chn.feishu.cn/docx/VZfAdXTJKor7TCxPrZdcbGYXnaf?from=from_copylink)
    - [基于 Service Team 提供的 blueprints 部署模板,同时支持 Slurm 和 EKS, 并且预置了 Ray Train 等框架,简化端到端部署](https://awslabs.github.io/ai-on-sagemaker-hyperpod/)

### Jupyter Notebooks
- [A gallery of interesting Jupyter Notebooks](https://github.com/jupyter/jupyter/wiki/A-gallery-of-interesting-Jupyter-Notebooks)
- [Set up a Jupyter Notebook Server on deep learning AMI](https://docs.aws.amazon.com/dlami/latest/devguide/setup-jupyter.html)

### Computer Vision
- [Use SageMaker for Automotive Image Classification](ai-ml/auto-image-classification/UseSageMaker4AutoImageClassification.md)
- [ML Bot Workshop](http://ml-bot.s3-website.cn-north-1.amazonaws.com.cn/)
- [IP Camera AI SaaS Solution](https://www.amazonaws.cn/en/solutions/ipc-ai-saas-solution/)
- [image classification using resnet](ai-ml/image-classification-resnet)
- [Open CV on Lambda](ai-ml/auto-image-classification/lambda_opencv.md)
- [OCR]
  - [MinerU is a tool that converts PDFs into machine-readable formats (e.g., markdown, JSON)](https://github.com/opendatalab/MinerU)
  - [Train and deploy OCR model on SageMaker](https://github.com/aws-samples/train-and-deploy-ocr-model-on-amazon-sagemaker)
  - [Scale YOLOv5 inference with Amazon SageMaker endpoints and AWS Lambda](https://aws.amazon.com/blogs/machine-learning/scale-yolov5-inference-with-amazon-sagemaker-endpoints-and-aws-lambda/)
  - [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR)
    - [PaddleOCR on SageMaker](https://aws.amazon.com/cn/blogs/machine-learning/onboard-paddleocr-with-amazon-sagemaker-projects-for-mlops-to-perform-optical-character-recognition-on-identity-documents/)
    - [PaddleOCR的轻量级车牌识别](https://github.com/PaddlePaddle/PaddleOCR/blob/release/2.7/applications/%E8%BD%BB%E9%87%8F%E7%BA%A7%E8%BD%A6%E7%89%8C%E8%AF%86%E5%88%AB.md)
  - [财务发票信息提取](https://github.com/ensean/invoice-ocr-demo)
    - 大模型读图 + PP-OCRv5 并行核对、画框: GPT-6.2 Sol、Claude Sonnet 5.5 直读图片均 99.0%；PaddleOCR-VL + 大模型 92.5%；PP-OCRv5 适合做坐标定位和核对
- [新希望-构建云上智慧牧场](https://aws.amazon.com/cn/blogs/china/smart-ranch-with-aws/)

### In-Database ML
- [Amazon Redshift ML: Create, train, and deploy machine learning (ML) models using familiar SQL commands](https://aws.amazon.com/redshift/features/redshift-ml/)

### ML Hardware
- [Hands-on Deep Learning Inference with Amazon EC2 Inf1 Instance](https://catalog.us-east-1.prod.workshops.aws/workshops/bcd3db22-8501-4888-a078-45a70034f802/en-US)
- [NVIDIA Dynamo is a high-throughput low-latency inference framework](https://github.com/ai-dynamo/dynamo)

### Robotics
- [Genesis-Embodied-AI](https://github.com/Genesis-Embodied-AI/Genesis)
- [NVIDIA Isaac Lab on AWS](https://catalog.us-east-1.prod.workshops.aws/workshops/075ce3fe-6888-4ea9-986e-5bdd1b767ef7/en-US)
- [云端机器人研发：在 AWS 实现 ROS 2 设备与 Isaac Sim 的 Lerobot 仿真及数据流](https://aws.amazon.com/cn/blogs/china/cloud-robotics-development-aws-ros2-isaac/)
- [Accelerate Physical AI Development from Prototype to Production with Amazon Kiro](https://aws.amazon.com/blogs/physical-ai/accelerate-physical-ai-development-from-prototype-to-production-with-amazon-kiro/)
- [Physical AI at AWS re:Invent 2026: the recap](https://aws.amazon.com/blogs/physical-ai/physical-ai-at-aws-reinvent-2026-the-recap/)
  - [re:Invent 2026 Physical AI 进展 Brief](ai-ml/physical-ai/reInvent2026_PhysicalAI_Brief.md) - 上面这篇 recap 的中文整理：模型层（Odyssey-3、FAR-1、Ergo）、算力（P7-Rubin、Trainium4）、工具链与数据层、Agent 管控（Strands Box、Greenlight）

### World Models
- [Learn World Models](https://github.com/datawhalechina/learn-world-model/blob/main/README-CN.md)

## GenAI

### GenAI Overview
  - [一文读懂AIGC](https://mp.weixin.qq.com/s/gLj4sfn5dOuZL1pwCKWqzg)
    - 跨模态深度学习模型CLIP（Contrastive Language-Image Pre-Training）
    - “对抗生成网络”GAN（Generative Adverserial Network）
    - Diffusion模型
  - [Token, Embeding, Self-Attention, Transformer, Vector, Encoding output 101](https://baoyu.io/pages/ft/generative-ai)
  - [ChatGPT Overview](https://mp.weixin.qq.com/s/gLj4sfn5dOuZL1pwCKWqzg)
  - [AIGC workshop](https://catalog.us-east-1.prod.workshops.aws/workshops/1ac668b1-dbd3-4b45-bf0a-5bc36138fcf1/zh-CN/1-introduction)
  - [三类场景赋能行业创新](https://mp.weixin.qq.com/s/iOsMwS_nysHn6O3F0_Vnbg)
  - [A guide to making your AI vision a reality](https://aws.amazon.com/cn/blogs/enterprise-strategy/a-guide-to-making-your-ai-vision-a-reality/)
  - [understand The tokenize](https://huggingface.co/spaces/Xenova/the-tokenizer-playground)
  - [图解AI三大核心技术：RAG、大模型、智能体](https://mp.weixin.qq.com/s/pe2Rn6O_1KyqfFbCtMpqiw)
  - [红杉 AI Ascent 2026 主题演讲全文译](https://mp.weixin.qq.com/s/rUdF81Reofw7ZbojM0zZwg?scene=334), [2026红杉美国年度分享：AGI已经到来，重新定义AI革命](https://mp.weixin.qq.com/s/kZ-9O-tGMcgoCXEZ897o4Q?scene=334)
  - [An update from Amazon engineering leadership on the role of the developer in the age of AI](https://www.aboutamazon.com/news/company-news/amazon-software-engineer-role-guideline-ai)
  - [从 AI 工具到自进化组织](ai-ml/ai-native/ai-tool-to-self-evolving-org-deck-1208.html) - 从工具、数字员工到 AI Native 组织再到自进化：以工作轨迹蒸馏专家经验，数字员工上岗前备好知识、权限、评测、审计四项底座，以 DRI 为支点组织 Agent，分层放权；1208 版新增试点任务选择与模型升级重测、Eval 作为 AI 时代的 PRD、Kimi MIRA 多 Agent 协作案例与记忆能力评估（[1201 版](ai-ml/ai-native/ai-tool-to-self-evolving-org-deck-1201.html)）

### Prompt Engineering
  - [Prompt engineering techniques and best practices with Claude3](https://aws.amazon.com/blogs/machine-learning/prompt-engineering-techniques-and-best-practices-learn-by-doing-with-anthropics-claude-3-on-amazon-bedrock/)
  - [Implementing advanced prompt engineering with Amazon Bedrock](https://aws.amazon.com/blogs/machine-learning/implementing-advanced-prompt-engineering-with-amazon-bedrock/)
  - [Evaluating prompts at scale with Prompt Management and Prompt Flows for Amazon Bedrock](https://aws.amazon.com/blogs/machine-learning/evaluating-prompts-at-scale-with-prompt-management-and-prompt-flows-for-amazon-bedrock/)
  - [Enhance performance of generative language models with self-consistency prompting](https://aws.amazon.com/blogs/machine-learning/enhance-performance-of-generative-language-models-with-self-consistency-prompting-on-amazon-bedrock/)
  - [Context Engineering 上下文工程](https://aws.amazon.com/cn/blogs/china/agentic-ai-infrastructure-practice-series-nine-context-engineering/)

### LLM Models
#### LLM Foundation
  - [KV Cache]
    - [Tiered KV cache for large LLMs on Amazon SageMaker HyperPod with Curvine](https://aws.amazon.com/blogs/machine-learning/tiered-kv-cache-for-large-llms-on-amazon-sagemaker-hyperpod-with-curvine/)
      - Curvine, a lightweight distributed cache filesystem, as the shared L2 tier (GPU to CPU to shared NVMe). Achieved up to a 100 percent cross-Pod cache hit rate, up to a 2.7x TTFT improvement, and cross-node L2 read latency of about 56 ms for a approximately 1,900-token prompt
#### Claude
  - [Claude Workshop]
    - [Amazon Bedrock Claude3 Workshop](https://catalog.us-east-1.prod.workshops.aws/workshops/17879811-bd5c-4530-8b85-f0042472f2a1/en-US)
    - [Claude Artifacts workshop](https://catalog.us-east-1.prod.workshops.aws/workshops/17879811-bd5c-4530-8b85-f0042472f2a1/zh-CN/corefeatures/frequently/artifact)
  - [Cost Optimization]
    - [maximizing-the-value-of-your-claude-code-sessions](https://claude.com/blog/maximizing-the-value-of-your-claude-code-sessions)
  - [Usage Performance Optimization]
    - [Fine-tune Anthropic’s Claude 3 Haiku in Amazon Bedrock to boost model accuracy and quality](https://aws.amazon.com/blogs/machine-learning/fine-tune-anthropics-claude-3-haiku-in-amazon-bedrock-to-boost-model-accuracy-and-quality/)
    - [Anthropic API Gateway Proxy: 无需修改代码即可在 Anthropic SDK 中使用 AWS Bedrock 上的各种大语言模型](https://github.com/aws-samples/sample-bedrock-api-proxy)
    - [Opus 4.7 + claude code 问题汇总 2026.04.20](https://amzn-chn.feishu.cn/docx/SA6ddWe4LoLeEsxyGIIcN1cJnpf)
    - [From developer desks to the whole organization: Running Claude Cowork in Amazon Bedrock](https://aws.amazon.com/cn/blogs/machine-learning/from-developer-desks-to-the-whole-organization-running-claude-cowork-in-amazon-bedrock/)
    - [Claude Platform on AWS: Anthropic’s native platform, through your AWS account](https://aws.amazon.com/blogs/machine-learning/introducing-claude-platform-on-aws-anthropics-native-platform-through-your-aws-account/)
    - [斯坦福 STORM 方法：怎样让 Claude 在几分钟内像博士一样做研究](ai-ml/chatgpt/claude/Claude-with-STORM-Research.md)
    - [Claude Opus 5.5 Showcase：HTML 动画与视频制作能力验证（临《兰亭集序》逐笔动画等）](https://github.com/liangruibupt/beyond-text-frontier-model-showcase/tree/master/opus-5.5)
#### OpenAI GPT
  - [GPT-OSS]
    - [Fine-tune OpenAI GPT-OSS models on Amazon SageMaker AI using Hugging Face libraries](https://aws.amazon.com/blogs/machine-learning/fine-tune-openai-gpt-oss-models-on-amazon-sagemaker-ai-using-hugging-face-libraries/)
    - [GPT OSS models from OpenAI are now available on SageMaker JumpStart](https://aws.amazon.com/cn/blogs/machine-learning/gpt-oss-models-from-openai-are-now-available-on-sagemaker-jumpstart/)
  - [GPT 闭源模型]
    - [OpenAI Chat Completions ↔️ Bedrock Responses API Adapter](https://github.com/wwwenwei-commits/bedrock_chat_adapter)
    - [GPT-6 Astra: 20 Real Examples From Useful to Almost Impossible](ai-ml/chatgpt/openai/gpt6_astra_20example.md)
    - [GPT 5.6 code example](ai-ml/chatgpt/openai/gpt56_luna_bedrock_sample.py)
  - [OpenAI Research]
    - [困惑度与智能 - Perplexity and Intelligence](https://openai.com/index/perplexity-and-intelligence/) 预训练模型在留出数据集上的困惑度（即交叉熵损失）作为跨开发者比较进展、制定共享安全标准的指标

#### Llama
  - [Use Llama 3.1 405B for synthetic data generation and distillation to fine-tune smaller models](https://aws.amazon.com/cn/blogs/machine-learning/use-llama-3-1-405b-to-generate-synthetic-data-for-fine-tuning-tasks/)
#### Nova
  - [Amazon Nova Multimodal understanding workshop](https://catalog.us-east-1.prod.workshops.aws/workshops/012d9c20-25dc-4065-bdb6-50e935e8bd9f/en-US/030-hands-on-labs)
  - [用 Amazon Bedrock 与 Nova 大模型构建客户之声解决方案](https://github.com/aws-samples/voice-of-customer-classification-for-retail-with-amazon-foundation-models)
  - [Amazon Nova Canvas and Amazon Nova Reel Workshop](https://catalog.us-east-1.prod.workshops.aws/workshops/66a0984a-ad2b-481f-a1cf-e7896ea9595b/en-US)
  - [Nova Sonic Speech-to-Speech Model Samples](https://github.com/aws-samples/amazon-nova-samples/tree/main/speech-to-speech)
    - [nova-sonic Web Demo](https://nova-sonic.teague.live/login)
    - [Amazon Nova Sonic (speech-to-speech) Workshop](https://catalog.us-east-1.prod.workshops.aws/workshops/5238419f-1337-4e0f-8cd7-02239486c40d/en-US)
  - [Nova MME nova-multimodal-embedding-model practice](https://aws.amazon.com/cn/blogs/china/amazon-nova-multimodal-embedding-model-practical-guide/)
  - [Amazon SageMaker Inference for custom Amazon Nova models](https://aws.amazon.com/blogs/aws/announcing-amazon-sagemaker-inference-for-custom-amazon-nova-models/)
    - [和 Nova Forge 是否有结合，或者两者如何进行定位? 这里提的是指轻量的微调，不是那种有数据混合的, 数据混合的还是采用 Nova Forge]
#### Deepseek
  - [Deepseek on AWS deployment](https://aws.amazon.com/cn/blogs/aws/deepseek-r1-models-now-available-on-aws/)
    - [DeepSeek R1]
      - [deploy-deepseek-r1-distilled-llama-models-with-amazon-bedrock-custom-model-import](https://aws.amazon.com/blogs/machine-learning/deploy-deepseek-r1-distilled-llama-models-with-amazon-bedrock-custom-model-import/)
      - [轻松部署DeepSeek-R1 671B动态量化模型](https://github.com/aws-samples/llm_deploy_gcr/blob/main/sagemaker/DeepSeek-R1-671b_dynamic-quants/deploy_and_test.ipynb)
      - [Graviton4 Run Deepseek](https://community.aws/content/2rhRJI6cxBa1Ib5f3TjsfPadpXs/deploying-deepseek-r1-distill-llama-70b-for-batch-inference-on-aws-graviton4)
      - [Build agentic AI solutions with DeepSeek-R1, CrewAI, and Amazon SageMaker AI](https://aws.amazon.com/cn/blogs/machine-learning/build-agentic-ai-solutions-with-deepseek-r1-crewai-and-amazon-sagemaker-ai/)
      - [使用亚马逊云科技自研芯片 Inferentia2 部署 DeepSeek R1 Distillation 模型（一）](https://aws.amazon.com/cn/blogs/china/deploying-the-deepseek-r1-distillation-model-using-amazon-inferentia2/)
      - [使用亚马逊云科技自研芯片 Inferentia2 部署 DeepSeek R1 Distillation 模型（二）](https://aws.amazon.com/cn/blogs/china/deploying-the-deepseek-r1-distillation-model-using-amazon-inferentia2-part-two/)
      - [本地 671B DeepSeek-Coder-V3/R1: 仅使用 14GB 显存和 382GB 内存运行其 Q4_K_M 版本](https://github.com/kvcache-ai/ktransformers/blob/main/doc/zh/DeepseekR1_V3_tutorial_zh.md)
      - [Hosting DeepSeek-R1 on Amazon EKS](https://github.com/aws-samples/deepseek-using-vllm-on-eks)
    - [DeepSeek V4.1 Flash]
      - [self-hosting-deepseek-v41-flash on EKS H200 with vLLM](https://builder.aws.com/content/3M9tijVjTbId4Gphwf9goaIqTBn/self-hosting-deepseek-v41-flash-and-gpt-oss-120b-on-amazon-eks-with-vllm-a-practical-guide)
#### China Other LLMs
  - [Baichuan on Sagemaker](ai-ml/chatgpt/OpenWeights/baichuan/baichuan-7b-cn.ipynb)
  - [ChatGLM on SageMaker](ai-ml/chatgpt/OpenWeights/chatglm/sagemaker-inference-chatglm.ipynb)
  - [ChatYuan on SageMaker](ai-ml/chatgpt/OpenWeights/chatyuan/chatyuan_sagemaker_byos.ipynb)
#### More Open-Source Model
  - [OpenWeights 目录索引](ai-ml/chatgpt/OpenWeights/README.md) - 按厂商（Amazon / Grok / Kimi / 国内模型）列出所有开放权重模型的示例脚本与笔记
  - [ColossalAI for LLM quick training](https://github.com/hpcaitech/ColossalAI)
  - [Amazon Ergo]
    - [Amazon Ergo-1.0 on Amazon Bedrock Example](ai-ml/chatgpt/OpenWeights/Amazon/ergo_bedrock.py) - Amazon 开放权重编码/Agent 模型（1.1T MoE，55B 激活，1M 上下文）：Chat Completions / Responses / Converse、工具调用、结构化输出、推理强度对比、输出预算 ≥8192 的原因、显式提示缓存、Web Search 服务端工具（含 us./global. 推理路由与数据驻留差异）
    - [用 Amazon Ergo-1.0 生成 Transformer 讲解视频](ai-ml/chatgpt/OpenWeights/Amazon/ergo_transformer_video.py) - 让 Ergo 一次生成 90 秒 SVG/JS 动画讲解页（分词→位置编码→自注意力 Q/K/V→多头→层→预测下一个词，带中文字幕），[record_video.py](ai-ml/chatgpt/OpenWeights/Amazon/record_video.py) 按帧渲染成 mp4；成品：[transformer_explainer.html](ai-ml/chatgpt/OpenWeights/Amazon/transformer_explainer.html) / [transformer_explainer.mp4](ai-ml/chatgpt/OpenWeights/Amazon/transformer_explainer.mp4)
  - [Z.ai GLM]
    - [GLM 5.x on Amazon Bedrock Example](ai-ml/chatgpt/OpenWeights/ZhipuAI/glm_bedrock.py) - GLM 5.4 / 5.3 / 5 一套脚本：账号能力探测、Chat Completions / Responses / Converse、工具调用、结构化输出、推理强度对比、显式提示缓存，以及制作视频与第一视角射击网页游戏两类生成案例
    - [GLM 5.x 在 Bedrock 上的测试报告](ai-ml/chatgpt/OpenWeights/ZhipuAI/glm_bedrock_test_report.md) - GLM 5.4/5.3 内部账号无法调用的原因、GLM 5 实测、与 Ergo-1.0 / Kimi K3 同提示词对比
  - [Gemma]
    - [Google DeepMind’s DiffusionGemma for Local AI](https://blogs.nvidia.com/blog/rtx-ai-garage-local-gemma-diffusion/) ([Blog](https://blog.google/innovation-and-ai/technology/developers-tools/diffusion-gemma-faster-text-generation/))
  - [Grok]
    - [Grok 4.3 Example](ai-ml/chatgpt/OpenWeights/Grok/grok43_bedrock_mantle.py)
    - [Grok 4.6 Example](ai-ml/chatgpt/OpenWeights/Grok/grok46_bedrock.py)
  - [Kimi]
    - [Kimi K3 on Amazon Bedrock Example](ai-ml/chatgpt/OpenWeights/Kimi/kimi_k3_bedrock.py) 
    - [用 Kimi K3 做 Coding Assistant: 单文件登月游戏实战](ai-ml/chatgpt/OpenWeights/Kimi/kimi_k3_coding_assistant_moon_lander.md) - OpenCode/OpenAI 兼容端点接入、提示词与迭代过程、Converse API 坑、无头验证脚本
      - [moon_lander.html 游戏本体](ai-ml/chatgpt/OpenWeights/Kimi/moon_lander.html) - 单文件无依赖，方向键控制姿态与升降，需在崎岖月面选择平坦着陆点并保持箭体直立
    - [鹈鹕骑自行车动画测试](ai-ml/chatgpt/OpenWeights/Kimi/pelican_bicycle.html) - 经典 pelican benchmark 的视频提示词版：Kimi K3（经 Kiro）生成的单文件 SVG/JS 10 秒动画（侧面跟拍 → 前视角 S 形骑行、车把与前轮随向偏转、双脚整周踩踏、前后轮同步），含 window.pelican 无头验证钩子；截图见 media/pelican-bicycle-*.png
#### vLLM and Ollama
  - [vllm_quickstart](ai-ml/chatgpt/vllm_ollama/vllm_quickstart.md)
  - [lightweight tool designed to simplify models deployment](https://github.com/aws-samples/easy-model-deployer)
  - [Testing LLM API performance with automated deployment and extensive test matrices: Throughput, First Token Latency, Percentiles, End-to-End Latency, Output Tokens Per Second](https://github.com/yytdfc/llm-performance-viz/blob/main/README_CN.md)

### Bedrock practice
  - [Patterns for Building Generative AI Applications on Amazon Bedrock](https://community.aws/posts/build-generative-ai-applications-with-amazon-bedrock)
  - [使用 Amazon SageMaker 和 Bedrock 构建营销场景端到端应用](https://aws.amazon.com/cn/blogs/china/build-end-to-end-applications-for-marketing-scenarios-using-amazon-sagemaker-and-bedrock/)
  - [使用 Amazon Bedrock 和 Amazon SageMaker，开启全新的生成式 AI ](https://dev.amazoncloud.cn/column/article/65dc1501e3b3f2107638534d)
  - [构建端到端生成式 AI 应用](https://catalog.us-east-1.prod.workshops.aws/workshops/4aec1efd-5181-46be-b7b1-2ee9292dae80/zh-CN)
  - [Amazon Bedrock Workshop](https://catalog.us-east-1.prod.workshops.aws/workshops/a4bdb007-5600-4368-81c5-ff5b4154f518/en-US)
  - [Amazon Bedrock Development Workshop - GCR](https://catalog.us-east-1.prod.workshops.aws/workshops/5501fb48-e04b-476d-89b0-43a7ecaf1595/en-US)
  - [open_artifacts_for_bedrock](https://github.com/aws-samples/open_artifacts_for_bedrock)
  - [GenAI Serverless ImmersionDay](https://immersionday.com/genai-serverless)
  - [streaming response from Amazon Bedrock with FastAPI on AWS Lambda](https://github.com/awslabs/aws-lambda-web-adapter/blob/main/examples/fastapi-response-streaming/README.md)
  - [为生成式 AI 产品打造持续的卓越用户体验——跨区域高可用弹性解决方案](https://aws.amazon.com/cn/blogs/china/creating-a-consistently-great-user-experience-for-generative-ai-products/)
  - [Why Claude 4 API Hits Rate Limits: Token Burndown Explained](https://community.aws/content/2xVZmCM5E7XXw0yqTEGgXYxRowk/bedrock-claude-4-burndown-rates)
  - [Use AWS PrivateLink to set up private access to Amazon Bedrock](https://aws.amazon.com/blogs/machine-learning/use-aws-privatelink-to-set-up-private-access-to-amazon-bedrock/)
  - [基于 Amazon SageMaker 和 LLaMA-Factory 打造一站式无代码模型微调部署平台 Model Hub](https://aws.amazon.com/cn/blogs/china/a-one-stop-code-free-model-fine-tuning-deployment-platform-based-on-sagemaker-and-llama-factory/)
  - [Bedrock API Key](ai-ml/chatgpt/bedrock/bedrock_APIKey_demo.py)
  - [Bedrock 多模型接入 – Bedrock Connector 部署与使用指南](https://aws.amazon.com/cn/blogs/china/bedrock-multi-model-access-bedrock-connector-deployment-and-usage-guide/)
    - [Bedrock Connector github repo](https://github.com/aws-samples/sample-connector-for-bedrock?tab=readme-ov-file)
    - [Customize Bedrock endpoint with VPC Interface Endpoint for L4 layer proxy](https://github.com/AutoJunjie/customize-bedrock-endpoint)

### Video in GenAI
  - [Video Understanding and Management]
    - [IPC GenAI 应用场景与方案概述](https://aws.amazon.com/cn/blogs/china/overview-of-ipc-genai-application-scenarios-and-solutions/)
    - [Video summarization](https://aws.amazon.com/blogs/media/video-summarization-with-aws-artificial-intelligence-ai-and-machine-learning-ml-services/)
    - [Intelligent video and audio Q&A with multilingual support using LLMs on Amazon SageMaker](https://aws.amazon.com/blogs/machine-learning/intelligent-video-and-audio-qa-with-multilingual-support-using-llms-on-amazon-sagemaker/)
    - [利用 Amazon Bedrock Data Automation（BDA）对视频数据进行自动化处理与检索](https://aws.amazon.com/cn/blogs/china/automating-video-data-processing-and-retrieval-using-amazon-bedrock-data-automation/)
  - [Generate Video]
    - [Nova Reel Prompt Optimizer](https://github.com/xiehust/reel_optimizer/tree/main)
    - [Qwen3-VL视觉Agent能力](https://mp.weixin.qq.com/s/c2UA8-WUxFo-Gyiru1nu7g)
    - [使用Amazon Nova模型实现自动化视频高光剪辑](https://aws.amazon.com/cn/blogs/china/automated-video-highlight-clipping-using-amazon-nova-model/)
    - [story2video 生视频](https://github.com/qingyuan18/open_vibe_video.git)
    - [MiniMax H3 on g7e（RTX PRO 6000 Blackwell Server Edition）](https://github.com/whn09/minimax_h3_g7e)
    - [MiniMax-H3 on B300（p6-b300.48xlarge，8×B300 SXM6 275 GB）](https://github.com/whn09/minimax_h3_b300)
    - [MiniMax H3 use case and prompt guide](https://vrfi1sk8a0.feishu.cn/wiki/VavPwU0XmiidWhkdGjtcbMHInKf)
    - [MiniMax H3 Enterprise Solution](https://vrfi1sk8a0.feishu.cn/wiki/DZGGwe9DaidFyQkcjg1c3hgSnbh)
  - [Coding Video]
    - [视频生成平台 Coding Video](https://gitlab.aws.dev/aws-gcr-solutions/industry-assets/me_ad/code-based-animation-video)
    - [Romotion on AWS](https://gitlab.aws.dev/lht/remotion-on-aws)
    - [SenseNova-6.8-Code2Video](https://github.com/OpenSenseNova/SenseNova-6.8-Code2Video/)
    - [Lin Ye kiloframe-genai-creative-studio](https://gitlab.aws.dev/linyesh/sample-kiloframe-genai-creative-studio)

### Audio in GenAI
  - [构建文生音场景定制化人声解决方案](https://aws.amazon.com/cn/blogs/china/build-a-customized-human-voice-solution-for-text-generation-audio-scenes/)
  - [构建实时音视频交互解决方案-TEN-Agent and Nova](https://mp.weixin.qq.com/s/u0AHpNuForY_9UjjjJiwiA)
  - [基于Amazon Bedrock 构建端到端实时语音助手](https://catalog.us-east-1.prod.workshops.aws/workshops/5a9a9de1-6dd7-43b1-ba60-fc3792d99c40/zh-CN) and [Amazon Bedrock的实时语音解决方案](https://aws.amazon.com/cn/blogs/china/building-an-end-to-end-real-time-voice-assistant-on-amazon-bedrock/)
  - [new-alexa-generative-AI](https://www.aboutamazon.com/news/devices/new-alexa-generative-artificial-intelligence)
  - [MiniMax Speech 2.5 3秒Clone你的声音，40种语言完美还原](https://mp.weixin.qq.com/s/Jqzrj5-V70LgPaP_ionBBQ)
  - [Kokoro-82M 开源 TTS on Lambda SnapStart — 免费男声配音生成](ai-ml/aigc/audio_models/Kokoro/README.md)

### Image in GenAI
  - [Stable Diffusion]
    - [stable-diffusion-webui self hosted on g4dn.xlarge with Ubuntu 22.04 LTS](https://github.com/AUTOMATIC1111/stable-diffusion-webui)
      - Remember run `sudo apt-get update` before `sudo apt install wget git python3 python3-venv`. 
      - Run `ssh -L 7862:localhost:7862 ubuntu@xxxx.xxx.xx.xxx` or `bash stable-diffusion-webui/webui.sh --share`
      - [Install Nvida Cuda](https://docs.nvidia.com/cuda/cuda-installation-guide-linux/)
      - [create-your-own-stable-diffusion-ui-on-aws](https://towardsdatascience.com/create-your-own-stable-diffusion-ui-on-aws-in-minutes-35480dfcde6a)
    - [sagemaker-stablediffusion-quick-kit](https://github.com/aws-samples/sagemaker-stablediffusion-quick-kit)
    - [Stabule Diffusion on EKS](https://aws.amazon.com/cn/blogs/china/stable-diffusion-image-generation-solution-based-on-amazon-eks/)
    - [Stable Diffusion Quick Kit 动手实践 – 基础篇](https://aws.amazon.com/cn/blogs/china/stable-diffusion-quick-kit-hands-on-practice-basics/)
    - [Stable Diffusion Extention hosting on AWS](https://awslabs.github.io/stable-diffusion-aws-extension/zh/architecture-overview/architecture-details/)
    - [SageMaker Notebook 机器学习服务轻松托管 Stable Diffusion WebUI](https://aws.amazon.com/cn/blogs/china/quickly-build-a-hosted-stable-diffusion-ai-drawing-visualization-environment-based-on-sagemaker-notebook/)
    - [Stable Diffusion on Amazon SageMaker Workshop](https://catalog.us-east-1.prod.workshops.aws/workshops/d9ca179a-3a36-4822-9f80-0b3ffcc26f37/en-US)
    - [inpaint-images-with-stable-diffusion-using-amazon-sagemaker-jumpstart](https://aws.amazon.com/blogs/machine-learning/inpaint-images-with-stable-diffusion-using-amazon-sagemaker-jumpstart/)
  - [open_artifacts_for_bedrock](https://github.com/aws-samples/open_artifacts_for_bedrock)
  - [SageMaker LMI+Streaming 构建 端到端GenAI Text2Image应用](https://catalog.us-east-1.prod.workshops.aws/workshops/4aec1efd-5181-46be-b7b1-2ee9292dae80/zh-CN)
    - [基于 Amazon SageMaker 使用 Grounded-SAM 加速电商广告素材生成](https://aws.amazon.com/cn/blogs/china/accelerated-e-commerce-ad-material-generation-using-grounded-sam-based-on-amazon-sagemaker-part-one/)
  - [ComfyUI]
    - [Deployment]
      - [ComfyUI_quickstart](ai-ml/aigc/ComfyUI/ComfyUI_quickstart.md)
      - [cost-effective-aws-deployment-of-comfyui](https://github.com/aws-samples/cost-effective-aws-deployment-of-comfyui)
    - [Integration and Usage]
      - [Luma Ray2的ComfyUI node集成](https://github.com/aws-samples/comfyui-llm-node-for-amazon-bedrock)
      - [基于 Amazon EKS 的 Stable Diffusion ComfyUI 部署方案](https://aws.amazon.com/cn/blogs/china/stable-diffusion-comfyui-deployment-solution-based-on-amazon-eks/)
      - [使用 Amazon EC2 构建 ComfyUI 结合 Krita 的实践](https://aws.amazon.com/cn/blogs/china/using-ec2-to-build-comfyui-and-combine-it-with-krita-practice/)
  - [Use case]
    - [莉莉丝项目组在 GenAI 的技术实践](https://aws.amazon.com/cn/blogs/china/lilith-farlight84-technical-practice-on-genai/)  
    - [莉莉丝项目组在大模型多模态上的实践](https://aws.amazon.com/cn/blogs/china/lilith-farlight84-practice-on-large-model-multi-modality/)
    - [open-gallery生图片](https://github.com/qingyuan18/open-gallery.git)
    - [不同模型的出图效果（附Prompt）](https://mp.weixin.qq.com/s/fz5AqZuRH9nFQnBmyk2B9Q)
  - [Amazon Nova 生成图片 Prompt](https://mp.weixin.qq.com/s/avxar5vm0ShNj_7bjoacgQ)
  - [GPT-Image-2]
    - [65个GPT Image 2实测用例（含Prompt）](https://mp.weixin.qq.com/s/f0vdYTP1Z9aDJeEkTonjhA)

### Scenario based GenAI
  - [Chatbot]
    - [Bedrock 赋能猛兽派对内部飞书创新智能问答](https://aws.amazon.com/cn/blogs/china/amazon-bedrock-empowers-sourcetech-internal-feishu-innovative-intelligent-qa/)
    - [使用 Amazon SageMaker + Amazon Bedrock 构建全语音智能问答助手](https://aws.amazon.com/cn/blogs/china/building-a-fully-voice-enabled-intelligent-question-answering-assistant-using-amazon-sagemaker-and-amazon-bedrock/)
    - [AI Powered Chatbot](https://mp.weixin.qq.com/s/9ePNLY6bybgW2GZH_lBFGw)
    - [Building a serverless document chat with AWS Lambda and Amazon Bedrock](https://aws.amazon.com/cn/blogs/compute/building-a-serverless-document-chat-with-aws-lambda-and-amazon-bedrock/)
  - [Text2SQL - Data Agent]
    - [DB-GPT与百川社区强强联手，无缝支持百川模型推理与Text2SQL微调](https://mp.weixin.qq.com/s/fL9zpWMVqxfTG3uvh7V6Gg)
    - [text2sql_gen_demo notebook](https://github.com/qingyuan18/llm-samples/blob/main/codegen/text2sql/text2sql_gen_demo.ipynb)
    - [Generative BI using RAG on AWS](https://github.com/aws-samples/generative-bi-using-rag)
    - [Data engineering agent - 面向业务的 AI Chatbot、面向系统的 Agent API，以及面向分析的 BI Dashboard，统一的 Agent 被交付](https://mp.weixin.qq.com/s/K5xvMr6M9w7DKYlvAoMsiQ)
    - [云器 Data Agent](https://mp.weixin.qq.com/s/r2nwY-9PW5EFUkyQeBlV9A)
    - [AI Agent for Data - Data Agent](https://github.com/xg-gh-25/SwarmAI/discussions/36)
    - [Dagster is a data orchestrator built for data engineers, with integrated lineage, observability, a declarative programming model, and best-in-class testability](https://docs.dagster.io/)
  - [Digital human and Role play]
    - [AIGC 助力电商虚拟试穿新体验](https://aws.amazon.com/cn/blogs/china/e-commerce-virtual-try-on-new-experience-based-on-aigc/)
    - [Towards General Purpose Virtual Try-on](https://github.com/xiezhy6/GP-VTON)
    - [How to improve user engagement with real-time AR effects using BytePlus Effects and Amazon IVS](https://aws.amazon.com/cn/blogs/media/how-to-improve-user-engagement-with-real-time-ar-effects-using-byteplus-effects-and-amazon-ivs/)
    - [硅基数字人HeyGem.ai模型](https://github.com/GuijiAI/HeyGem.ai)
  - [OCR]
    - [使用 Bedrock Agent 实现发票查询知识库和开发票](https://catalog.us-east-1.prod.workshops.aws/workshops/180cd73a-ccaf-4ade-9e5d-cf964c637638/zh-CN/0-0-introduction)
    - [Amazon Nova 助力功夫源：提升金融数据分析效率，推动量化投资普惠化](https://aws.amazon.com/cn/blogs/china/amazon-nova-helps-kungfu-trader-unlock-intelligent-quantitative-analysis/)
    - [Bedrock 大语言模型加速 OCR 场景精准提取](https://aws.amazon.com/cn/blogs/china/amazon-bedrock-large-language-model-accelerates-accurate-extraction-of-ocr-scenes/)
    - [Large Language and Vision Assistant](https://llava-vl.github.io/)
  - [VOC]
    - [使用 Amazon Bedrock，Claude3 和 CrewAI 构建应用商城用户评论分析工具](https://aws.amazon.com/cn/blogs/china/build-an-app-store-user-review-analysis-tool-using-amazon-bedrock-claude3-and-crewai/)
    - [如何基于 Amazon Bedrock 构建电商评论分析（VOC）系统](https://aws.amazon.com/cn/blogs/china/how-to-build-an-e-commerce-review-analysis-voc-system-based-on-amazon-bedrock/)
  - [Content moderation]
    - [基于亚马逊云科技 AI 服务打造多模态智能化内容审核](https://aws.amazon.com/cn/blogs/china/multi-modal-intelligent-content-review-based-on-aws-ai-services/)
    - [使用Amazon Nova Lite实现多快好省的智能视频审核](https://aws.amazon.com/cn/blogs/china/using-amazon-nova-lite-to-implement-efficient-and-cost-effective-video-moderation/)
  - [Translate]
    - [基于 AWS 服务实现具备专词映射能力的大语言模型翻译](https://aws.amazon.com/cn/blogs/china/implementing-llm-translation-with-word-mapping-capabilities-based-on-aws-services/)
    - [使用 Amazon Translate 自动翻译PPT](https://aws.amazon.com/cn/blogs/china/translating-presentation-files-with-amazon-translate/)
    - [pptx-translator - Python script that translates pptx files using Amazon Translate service.](https://github.com/aws-samples/pptx-translator)
  - [Traditional NLP]
    - [NLP and Text Classification by using blazing text](ai-ml/classification/toutiao-text-classfication-dataset-master)
    - [Use AWS SageMaker BlazingText to process un-balance data for text multiple classification](https://amazonaws-china.com/cn/blogs/china/use-aws-sagemaker-blazingtext-to-multi-classify-unbalanced-text/) [The git repo](https://github.com/zhangbeibei/sagemaker-unbalanced-text-multiclassification)
    - [Chinese-BERT](https://github.com/ymcui/Chinese-BERT-wwm)
  - [Forecasting]
    - [Forecasting scalar (one-dimensional) time series data](ai-ml/prediction/README.md)
    - [GluonTS for time series data](https://github.com/whn09/gluonts_sagemaker)
  - [Fraud Detection]
    - [SageMaker End-to-End Demo- Fraud Detection for Auto Claims](https://aws.amazon.com/blogs/machine-learning/architect-and-build-the-full-machine-learning-lifecycle-with-amazon-sagemaker/) and [github repo](https://github.com/aws/amazon-sagemaker-examples/tree/master/end_to_end)
  - [Recommandation]
    - [Amazon Personalize workshop](https://github.com/nwcd-samples/Personalize_workshop_CHN)
    - [Amazon Personalize Get Start](https://github.com/aws-samples/amazon-personalize-samples/tree/master/getting_started)
  - [Prediction Maintenance]
    - [Using AWS IoT and Amazon SageMaker to do IoT Devices Predictive Maintenance](iot/IOT-SageMaker-Predictive-Maintenance/README.md)
    - [IoT Time-series Forecasting for Predictive Maintenance](https://github.com/aws-samples/amazon-sagemaker-aws-greengrass-custom-timeseries-forecasting)
  - [Contact Center]
    - [华宝新能 拓展 GenAI 在客户服务领域的新场景](https://aws.amazon.com/cn/blogs/china/new-use-cases-for-generative-ai-in-customer-service/)
  - [Labeling]
    - [使用 Amazon SageMaker Ground Truth 标记 3D 点云](https://aws.amazon.com/cn/blogs/china/new-label-3d-point-clouds-with-amazon-sagemaker-ground-truth/) and [guide](https://docs.amazonaws.cn/sagemaker/latest/dg/sms-point-cloud.html)
  - [CV Labeling]
    - [cvat-on-aws-china](https://github.com/aws-samples/cvat-on-aws-china)
    - [CV Labeling: VOTT](https://github.com/microsoft/VoTT/releases)

### Knowledge Base
  - [AWS Context 整体介绍：让 Agent 懂业务、口径一致、结果可追溯](ai-ml/context/AWS-Context-overview.md) - 2026-12-01 GA 的 AWS Context：Context Graph 的核心概念（Agent Context / Connection / Ontology / Curation Policy）、架构与生命周期、数据源与 GA / preview 边界、MCP 工具与接入、身份感知治理、定价（AWS 一方结构化源建图免费，$0.04 / agent unit，首 30 天 3,750 个）、BBVA 等客户证据及口径
  - [AWS Context 与 Knowledge Base 的差异和集成](ai-ml/context/AWS-Context-and-KnowledgeBase.md) - 两者的定位与选型（"跑鞋挤脚能不能退"该走哪条路）、退货 Agent 参考架构、退货场景本体（实体 / 关系 / 本体关系图 / Turtle / SHACL 规则 / 一次问答的图遍历），以及可运行的 Demo：本体推理脚本、Strands Agent 版、接入 Bedrock KB（metadata filter 精确取条款原文）、AgentCore Runtime 部署
#### RAG - retrieval-augmented generation
  - [Smart Search 基于智能搜索的大语言模型增强方案](https://catalog.us-east-1.prod.workshops.aws/workshops/486e5ddd-b414-4e7f-9bfd-3884a89353e3/zh-CN)
  - [Smart Search V2 基于智能搜索的大语言模型增强方案2](https://catalog.us-east-1.prod.workshops.aws/workshops/3973557a-0853-41f6-9678-00ae171ba1f6/zh-CN/03cdkinstall/30preinstall)
  - [基于智能搜索和大模型打造企业下一代知识库](https://aws.amazon.com/cn/blogs/china/intelligent-search-based-enhancement-solutions-for-llm-part-two/)
  - [基于智能搜索和大模型打造企业下一代知识库 之 制造/金融/教育/医疗行业实战场景](https://aws.amazon.com/cn/blogs/china/intelligent-search-based-enhancement-solutions-for-llm-part-four/)
  - [基于 RDS 和 Confluence 数据源构建端到端的RAG](https://aws.amazon.com/cn/blogs/china/build-an-end-to-end-rag-application-based-on-rds-and-confluence-data-sources/)
  - [基于大语言模型和推荐系统构建电商智能导购机器人](https://aws.amazon.com/cn/blogs/china/build-an-e-commerce-intelligent-shopping-guide-robot-based-on-large-language-model-and-recommendation-system/)
  - [基于大语言模型知识问答应用落地实践 – 知识召回调优](https://aws.amazon.com/cn/blogs/china/practice-of-knowledge-question-answering-application-based-on-llm-knowledge-base-construction-part-4/)
  - [基于LLM 和 Amazon Opensearch 或 Amazon Kendra 打造企业私有知识库](https://aws.amazon.com/cn/blogs/china/intelligent-search-based-enhancement-solutions-for-llm-part-one/)
  - [基于Amazon Open Search+大语言模型的智能问答系统](https://catalog.us-east-1.prod.workshops.aws/workshops/158a2497-7cbe-4ba4-8bee-2307cb01c08a)
  - [GenAI Data Foundation Workshop - Healthcare RAG chatbot](https://catalog.us-east-1.prod.workshops.aws/workshops/973a358a-1e5c-44ed-8589-4e480f597c77/en-US)
  - [RAGChecker for RAG health check](https://github.com/amazon-science/RAGChecker)
  - [New APIs in Amazon Bedrock to enhance RAG applications](https://aws.amazon.com/blogs/aws/new-apis-in-amazon-bedrock-to-enhance-rag-applications-now-available/)
  - [RAG 挑战赛冠军方案解析：从数据解析到多路由器检索的工程实践](https://mp.weixin.qq.com/s/VPidqY02ngsrnXhpOol3_A)
  - [Build a RAG based question answer solution using Amazon Bedrock Knowledge Base, vector engine for Amazon OpenSearch Service Serverless and LangChain](https://github.com/aws-samples/bedrock-kb-rag-workshop/blob/main/blog_post.md)
  - [Create an agentic RAG application with LlamaIndex, and Mistral in Amazon Bedrock](https://aws.amazon.com/blogs/machine-learning/create-an-agentic-rag-application-for-advanced-knowledge-discovery-with-llamaindex-and-mistral-in-amazon-bedrock/)

#### LLM based KB
- [karpathy A pattern for building personal knowledge bases using LLMs - LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
- [WeKnora — 让文档活起来：RAG、Agent 推理与自动 Wiki 一体化的知识框架](https://github.com/Tencent/WeKnora/blob/main/README_CN.md)

### Vector database
  - [RDS for PostgreSQL now supports pgvector for simplified ML model integration](https://aws.amazon.com/cn/about-aws/whats-new/2023/05/amazon-rds-postgresql-pgvector-ml-model-integration/)
  - [FlagEmbedding - retrieval, classification, clustering, or semantic search. And it also can be used in vector databases for LLMs](https://huggingface.co/BAAI/bge-large-zh)
  - [S3 Vectors: First cloud storage with native vector support at scale](https://aws.amazon.com/blogs/aws/introducing-amazon-s3-vectors-first-cloud-storage-with-native-vector-support-at-scale/)
    - [Amazon S3 Vectors: Revolutionizing AI Data Storage with Use Cases](https://repost.aws/articles/ARY9EKiGFISfisAyvigDX3lQ/amazon-s3-vectors-revolutionizing-ai-data-storage-with-use-cases)
    - [Amazon S3 Vectors Embed CLI](https://github.com/awslabs/s3vectors-embed-cli)

### Deep Research
  - [deep-research-system-card](https://cdn.openai.com/deep-research-system-card.pdf)

### GenAI Business Application
  - [Quick Suite]
    - [A Complete Guide to Amazon Quick Suite - HR scenario](https://catalog.us-east-1.prod.workshops.aws/workshops/119307ce-4c43-4e96-887c-cd8454b3d229/en-US) 
      - [规模化HR团队（SSC/HRBP/COE）Quick Desktop workshop](https://catalog.us-east-1.prod.workshops.aws/workshops/57d4c79a-b861-4b25-b1bd-645561005bef/zh-CN)
      - [HR 全流程 AI 实践素材包，覆盖候选人分析、岗位调研与面试准备、简历结构化与人才库分析、人才成长可视化及市场人才趋势研究五大场景](https://github.com/wanglingxiao123/HR-Quick-Workshop)
      - [Quick Flow workshop](https://catalog.us-east-1.prod.workshops.aws/workshops/a8484e57-2e30-40ee-bd98-0122f0d05acc/en-US)
  - [Quick Desktop]
    - [quick-dingtalk-mcp](https://github.com/keithyt06/quick-dingtalk-mcp)
    - [feishu-quick-mcp](https://amzn-chn.feishu.cn/wiki/GHWLwdSv4ipMyUkA71vcHhxFnfh)
      - [lark-cli 本地 Stdio MCP](https://github.com/zhuermu/lark-cli-mcp)
      - [为 Amazon Quick Desktop 提供飞书工具能力的远程 MCP 服务](https://aws.amazon.com/cn/blogs/china/amazon-quick-build-mcp-service-design-practice/)
    - [用 Amazon Quick Desktop 实现小红书从选题到发布的全流程自动化](https://events.amazoncloud.cn/labs/cloudlab-quick-rednote)
    - [Amazon Quick Web & Desktop 企业级 Agentic AI 实战工作坊](https://catalog.us-east-1.prod.workshops.aws/workshops/1477fb37-26c3-4ccc-ac93-380b5b8e0bed/zh-CN)
      - [AWS use the Quick for productivity](https://aws.highspot.com/spots/675fe87775c84fc3050351dd?list=6a4f3d1ba1e86e17a6bcadd1&overview=false)
      - [Amazon Quick 实践经验集合](https://amzn-chn.feishu.cn/docx/PdapdpQsFoxRT9xVcf4cblzqnwd)
    - [Quick 企业版如何配置desktop 和web 使用同一个账号登陆]
      - [Amazon Quick 身份体系选型与 SSO 集成完整指南](https://amzn-chn.feishu.cn/docx/ChBUdoenDoKVEvxJ5tZccaOinNd)
      - [Amazon Quick IDP 集成概览](https://amzn-chn.feishu.cn/docx/AZkpd4CU1oArdRx41JXcQja7nzg)
        - [如何利用IAM Identity Center用户直接登录Quick Desktop - 主要使用 IAM Identity Center + Amazon Cognito](https://amzn-chn.feishu.cn/docx/Tx12dsQR7oBy6uxbp9zckig0n8g)
        - [使用 Keycloak 作为 IDP 实现 Amazon Quick SSO 配置指南 - 对于没法使用Amazon Cognito](https://amzn-chn.feishu.cn/docx/NmKkdOcZAo60DPxRB2zcUnxLnff)
        - [Okta + IAM Identity Center 配置指南](https://amzn-chn.feishu.cn/docx/UGsOdKOYnoRgqFxfhFpcFljinWf)
        - [Quick 开通订阅与 Google Workspace SSO 完整手册](https://amzn-chn.feishu.cn/docx/NGWwd9g14o2CpVxXhdxczIx3nxb)
        - [钉钉 IDaaS 对接 Amazon Quick Desktop OIDC 配置方案](https://amzn-chn.feishu.cn/wiki/Dxi2wyxMjirnVNkE7T5cRLsnnSk)
        - [Amazon_Quick_Desktop_飞书OIDC对接方案](https://amzn-chn.feishu.cn/wiki/BQZTw5ZkqiK9Mak6LAdcPX9Fnwf)
        - [Entra ID + IAM Identity Center 配置指南](https://aws.amazon.com/cn/blogs/china/microsoft-entra-id-integration-iam-identity-center-implement/)

## Agentic AI

### Agent Harness
#### Agent Harness Engineering Overview
  - [真正的 Agent Harness 工程](https://github.com/shareAI-lab/learn-claude-code/blob/main/README-zh.md)
  - [Agent 圈深度研究报告：五大方向 + Agentic AI 全景](https://my.feishu.cn/docx/AqZfdCQpIoDsKlxWgHUcrOTynQd)
  - [OpenAI Harness Engineering 深度研究报告](https://my.feishu.cn/docx/JWvmd0JX6oRXYDxTLKHcTypInfe)
    - [在智能体优先的世界中利用 Codex Harness-engineering](https://openai.com/zh-Hans-CN/index/harness-engineering/)
  - [Harness Agent design example](https://github.com/xg-gh-25/SwarmAI)
  - [AgentCore Harness - Go from idea to production-grade agent in minutes](https://aws.amazon.com/blogs/machine-learning/amazon-bedrock-agentcore-harness-is-now-generally-available-go-from-idea-to-production-grade-agent-in-minutes/)
  - [取之有度，用之有节——从 Harness 视角破解 Agent 应用 Token 爆炸难题](https://aws.amazon.com/cn/blogs/china/harness-agent-application-token/)

#### Agent Memory
  - [How We Built a 4-Layer Progressive Memory System](https://github.com/xg-gh-25/SwarmAI/discussions/37)

#### Prompt Caching
  - [Getting started with Bedrock prompt_caching](https://github.com/aws-samples/amazon-bedrock-samples/blob/main/introduction-to-bedrock/prompt-caching/getting_started_with_prompt_caching.ipynb)
  - [Prompt caching on amazon bedrock](https://aws.amazon.com/blogs/machine-learning/effectively-use-prompt-caching-on-amazon-bedrock/)
  - [Bedrock Claude 模型 Prompt Cache · 多轮命中动画演示](https://ds470b74heox1.cloudfront.net/)

#### AWS Agentic AI基础设施实践经验系列
  - [Agentic AI基础设施实践经验系列（一）：Agent应用开发与落地实践思考](https://aws.amazon.com/cn/blogs/china/agentive-ai-infrastructure-practice-series-1)
  - [Agentic AI基础设施实践经验系列（二）：专用沙盒环境的必要性与实践方案](https://aws.amazon.com/cn/blogs/china/agentic-ai-sandbox-practice/)
  - [Agentic AI基础设施实践经验系列（三）：Agent记忆模块的最佳实践](https://aws.amazon.com/cn/blogs/china/agentic-ai-infrastructure-deep-practice-experience-thinking-series-three-best-practices-for-agent-memory-module)
  - [Agentic AI基础设施实践经验系列（四）：MCP服务器从本地到云端的部署演进](https://aws.amazon.com/cn/blogs/china/agentic-ai-infrastructure-practice-experience-series-four-mcp-server-from-local)
  - [Agentic AI基础设施实践经验系列（五）：Agent应用系统中的身份认证与授权管理](https://aws.amazon.com/cn/blogs/china/agentic-ai-infrastructure-practice-series-5/)
  - [Agentic AI基础设施实践经验系列（六）：Agent质量评估](https://aws.amazon.com/cn/blogs/china/agent-quality-evaluation/)
  - [Agentic AI基础设施实践经验系列（七）：可观测性在Agent应用的挑战与实践](https://aws.amazon.com/cn/blogs/china/agentic-ai-infrastructure-practice-series-7/)
  - [Agentic AI基础设施实践经验系列（八）：Agent应用的隐私和安全](https://aws.amazon.com/cn/blogs/china/privacy-and-security-of-agent-applications)
  - [Agentic AI基础设施实践经验系列（九）：Context Engineering 上下文工程](https://aws.amazon.com/cn/blogs/china/agentic-ai-infrastructure-practice-series-nine-context-engineering/)

### Agent workflow and Framework
  - [AWS Multi-Agent-Orchestrator - Agent Squard - Flexible and powerful framework for managing multiple AI](https://github.com/awslabs/multi-agent-orchestrator)
    - [Design multi-agent orchestration with reasoning](https://aws.amazon.com/cn/blogs/machine-learning/design-multi-agent-orchestration-with-reasoning-using-amazon-bedrock-and-open-source-frameworks/)
  - [AWS announces new innovations for building AI agents at AWS Summit New York 2025](https://www.aboutamazon.com/news/aws/aws-summit-agentic-ai-innovations-2025?utm_source=internalcomms&utm_medium=atoz)
    - [Enabling customers to deliver production-ready AI agents at scale](https://aws.amazon.com/blogs/machine-learning/enabling-customers-to-deliver-production-ready-ai-agents-at-scale/)
    - [Agentic Design Patterns - A Hands-On Guide to Building Intelligent Systems](https://github.com/ginobefun/agentic-design-patterns-cn/tree/main)
  - [LangChain and LangGraph]
    - [LangChain for LLM Application Development](https://www.deeplearning.ai/short-courses/langchain-for-llm-application-development/?continueFlag=40c2724537472cbb3553ce1582e0db80)
  - [Dify - an open-source large language model (LLM) application development platform](https://docs.dify.ai/v/zh-hans)
    - [使用 Dify 集成 Bedrock Claude3 开启生成式 AI 之旅](https://aws.amazon.com/cn/blogs/china/get-started-with-generative-ai-by-integrating-bedrock-claude3-with-dify/)
    - [Claude for BRClient and Dify: Prompt, RAG, and Agent](https://studio.us-east-1.prod.workshops.aws/workshops/public/6204b3c5-2adb-45fc-8d55-b7db668f274e)
    - [BRConnector Lab](https://catalog.us-east-1.prod.workshops.aws/workshops/6c6208fc-2412-489d-9df5-49432ea76993/zh-CN)
    - [Rapidly Build GenAI Apps with Dify](https://catalog.us-east-1.prod.workshops.aws/workshops/2c19fcb1-1f1c-4f52-b759-0ca4d2ae2522/zh-CN/introduction)
    - [基于 Amazon EKS 部署高可用 Dify](https://aws.amazon.com/cn/blogs/china/deploying-high-availability-dify-based-on-amazon-eks/)
    - [Dify deployment on serverless](https://github.com/aws-samples/sample-serverless-dify-stack)
    - [硅基流动+DeepSeek+Dify全栈开发实战](https://catalog.us-east-1.prod.workshops.aws/workshops/87e070e2-5621-4c94-9285-529514ec4454/en-US)
  - [Other Agent tools]
    - [Chatbot Portal with Agent](https://github.com/aws-samples/Intelli-Agent)
    - [swift-chat mobile app for GenAI](https://github.com/aws-samples/swift-chat)
    - [Super Agent on AgentCore](https://github.com/vorale/super-agent)
    - [AgentX]
    - [The Agent–User Interaction (AG-UI) Protocol](https://docs.ag-ui.com/introduction)
      - AG-UI 本身不是 UI 框架，它是一个协议。在"Agent 后端 ↔ 用户前端"这一层，用事件流的方式统一规定 Agent 怎样把消息、工具调用、状态更新和 UI 推送到前端
  - [Amazon Bedrock Agents]
    - [基于MCP构建端到端的AI-Agent应用工作坊 - Bendrock Agents, Strands Agents, AgentCore](https://catalog.us-east-1.prod.workshops.aws/workshops/d674f40f-d636-4654-9322-04dafc7cc63e/zh-CN/0-introduction)
      - [Amazon Bedrock Agent Samples](https://github.com/awslabs/amazon-bedrock-agent-samples)
      - [Bedrock Agent hands on](ai-ml/chatgpt/agent/bedrock_agents)
      - [Amazon Bedrock Agent 动手练习工作坊](https://github.com/xina0311/amazon-bedrock-agent-workshop-for-gcr)
      - [Amazon Bedrock Agents Workshop](https://catalog.workshops.aws/agents-for-amazon-bedrock/en-US)
  - [Strands Agents](https://strandsagents.com/)
    - [Strands Agent Hands On](ai-ml/chatgpt/agent/strands_agents)
    - [Open Protocols for Agent Interoperability Part 1: Inter-Agent Communication on MCP](https://aws.amazon.com/cn/blogs/opensource/open-protocols-for-agent-interoperability-part-1-inter-agent-communication-on-mcp/)
    - [Learning-Strands-Agents](https://github.com/davidshtian/Learning-Strands-Agents)
    - [Introducing Strands Agents, an Open Source AI Agents SDK](https://aws.amazon.com/tw/blogs/opensource/introducing-strands-agents-an-open-source-ai-agents-sdk/)
    - [亚马逊云科技中国区构建 Agentic AI 应用实践指南](https://aws.amazon.com/cn/blogs/china/practical-guide-to-building-agentic-ai-applications-for-aws-china-region/)
    - [Strands Agent Example](https://github.com/aws-samples/sample_agentic_ai_strands)
    - [agenticai-memory-patterns-with-strands-sdk](https://builder.aws.com/content/2z6ITJXONL0Lu9nrkWopb3mLIQU/agenticai-memory-patterns-with-strands-sdk)
    - [Strands Agents SDK 1.0](https://aws.amazon.com/blogs/opensource/introducing-strands-agents-1-0-production-ready-multi-agent-orchestration-made-simple/)
    - [Agentic AI on EKS Workshop](https://catalog.us-east-1.prod.workshops.aws/workshops/f795222d-a4e1-4610-8ffa-170319c282c0/en-US/02-single-agent)
    - [Strands Agents Open Studio](https://github.com/xiehust/strands_studio_ui)

### Agent Technology
#### Agent to Agent - A2A
  - [A2A protocol](https://a2aprotocol.ai/)
#### Computer use and browser use
  - [Compute use demo](https://github.com/noteflow-ai/demo/blob/main/Computer-Use-Demo.md)
#### Agent Skill
  - [Equipping agents for the real world with Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)
  - [Agent Skills 逆向工程解密，用Strands Agents SDK完美实现Agent Skills](https://mp.weixin.qq.com/s/oE2S0jMWyFjkYL4ZZvmamQ)
#### Agent Client Protocol (ACP)
  - [Get started with the Agent Client Protocol](https://agentclientprotocol.com/get-started/introduction)
  - [把 Kiro CLI 当作 Agent SDK：一键订阅即可构建你的Agent应用](https://aws.amazon.com/cn/blogs/china/use-kiro-cli-as-agent-sdk-build-your-agent-app-with-one-click-subscription/)
    - [Kiro CLI ACP](https://kiro.dev/docs/cli/acp/)
    - [Kiro CLI ACP + 飞书](https://github.com/xufanglin/acp-link)
  - [Ecs + Claude Code也是做的ops agent已经加了teams，slack，飞书插件](https://github.com/warren830/opsagent)
#### MCP
  - [MCP official site](https://github.com/modelcontextprotocol/servers)
  - [MCP Servers Explained: What They Are, How They Work, and Why Cline is Revolutionizing AI Tools](https://cline.bot/blog/mcp-servers-explained-what-they-are-how-they-work-and-why-cline-is-revolutionizing-ai-tools)
  - [Anthropic 发布了 Streamable HTTP](https://mp.weixin.qq.com/s/9y-VBbP31I8wXur5vEN4Ug)
    - [使用 Amazon Lambda 快速部署 Streamable HTTP Github MCP Server](https://aws.amazon.com/cn/blogs/china/deploy-streamable-http-github-mcp-server-using-amazon-lambda/)
  - [MCP Server hosting]
    - [GCR MCP on Serverless](https://github.com/aws-samples/sample-serverless-mcp-server)
    - [GCR Sample MCP Servers](https://github.com/aws-samples/aws-mcp-servers-samples)
    - [AWS MCP Server List](https://github.com/awslabs/mcp/)
    - [Introducing AWS Serverless MCP Server blog](https://aws.amazon.com/cn/blogs/compute/introducing-aws-serverless-mcp-server-ai-powered-development-for-modern-applications/)
    - [Playwright MCP Server on Fargate](https://www.notion.so/Playwright-MCP-Server-AWS-Fargate-EKS-1de408b04809808c8604f56fef3cf565?pvs=4)
    - [Automating AI-assisted container deployments with the Amazon ECS MCP Server](https://aws.amazon.com/cn/blogs/containers/automating-ai-assisted-container-deployments-with-amazon-ecs-mcp-server/)
    - [Accelerating application development with the Amazon EKS MCP server](https://aws.amazon.com/blogs/containers/accelerating-application-development-with-the-amazon-eks-model-context-protocol-server/)
  - [MCP Demo]
    - [MCP on Amazon Bedrock](ai-ml/chatgpt/claude/mcp/demo_mcp_on_amazon_bedrock.md)
    - [sample-agentic-ai-web](https://github.com/aws-samples/sample-agentic-ai-web)
    - [A sample MCP server for understanding cloud spend](https://github.com/aws-samples/sample-cloud-spend-mcp-server)
  - [Use Case]
    - [从零构建 MCP 架构下的 Agentic RAG 系统](https://mp.weixin.qq.com/s/11jlAQkL008Tuq_vEyjjTg)
    - [飞书 Remote MCP 配置](https://amzn-chn.feishu.cn/wiki/B5aawkRUdiusxgkvtkNcXAfDnkd) 
### RLHF
  - [Align Meta Llama 3 to human preferences with DPO](https://aws.amazon.com/blogs/machine-learning/align-meta-llama-3-to-human-preferences-with-dpo-amazon-sagemaker-studio-and-amazon-sagemaker-ground-truth/)
  - [Thinking-Claude make Claude as GPTo1](https://github.com/richards199999/Thinking-Claude/tree/main)
  - [Residual Connections Are Getting an Upgrade (mHC)](https://www.youtube.com/watch?v=jYn_1PpRzxI&t=165s)
  - [agentic-Reinforce-Learning](https://liangruibupt.github.io/agentic-rl-learning/index.html)
### RSI
  - [什么是 RSI](https://tcnqqhascf7s.feishu.cn/docx/AoCXdzWZUoXKrDxpSDqcDRMUnje)
    - [RSI的核心 - AI 改善自己的研究能力，用改善后的能力继续研究自身]
      - 检验新版能力回流之后，能否在公平预算与独立评测下，提高后续自我改进的效率；再观察这种收益能否跨代持续，甚至形成加速
      - 可信评测决定它是不是真的进步；资源与研究难度决定循环能跑多快；目标和权限约束决定它朝什么方向改进。
      - 递归闭环是机制，持续收益是实验结果，智能爆炸则是需要更多条件支持的推断: 跨任务泛化、完整资源成本，以及改进效率是否持续上升
      - 闭环不等于收益。 改进成果回流到下一轮，就形成了递归机制；泛化能力、资源成本和改进效率，用来判断这个机制是否真的有效。
      - 收益不等于加速。 如果研究能力提升得比下一次突破的难度更快，循环可能加速；反之，就可能放缓、停滞，甚至退化。还记得那道题：研究能力翻倍，研究工作量变成三倍，升级反而更慢
  - [智谱RSI最新进展](https://mp.weixin.qq.com/s/DYb3h90ulTXEEdXsjg-L6g)

### Agent Infra
  - [E2B]
    - [e2b-dev Github](https://github.com/e2b-dev/E2B)
    - [E2B on AWS](https://github.com/aws-samples/sample-e2b-on-aws)
    - [E2B 与 AgentCore Runtime API 对照：管理层与运行时调用](ai-ml/chatgpt/agent/e2b/E2B%20与%20AgentCore%20Runtime%20API%20对照：管理层与运行时调用-2026-11-02.md) - 管理层与运行时调用逐项对照、Runtime 兼容 SDK 的实现路径、InvokeAgentRuntime 认证授权
      - [AgentCore provider for the official E2B SDK](https://github.com/vokako/e2b-agentcore)
  - [Kata Container]
    - [Kata Container - a secure container runtime with lightweight virtual machines that feel and perform like containers, but provide stronger workload isolation using hardware virtualization technology as a second layer of defense](https://katacontainers.io/)
  - [FlexAI - Architect and deploy advanced Agentic AI platforms on Amazon EKS](https://catalog.us-east-1.prod.workshops.aws/workshops/26ab2b07-9621-4e0c-bc44-3f7fef388cb7/en-US)
    - [GenAI on EKS Starter Kit](https://github.com/aws-samples/sample-genai-on-eks-starter-kit)
  - [Lambda MicroVM]
    - [Lambda MicroVMs 适用场景与 Samples 总结](ai-ml/chatgpt/agent/lambdaMicroVM/Lambda-MicroVM-Use-Cases.md)
    - [Agent Sandbox 选型](ai-ml/chatgpt/agent/lambdaMicroVM/Agent-Sandbox-Options.md) - 按功能逐层过滤的选型漏斗：Code Interpreter → AgentCore Runtime → Lambda MicroVMs → Nitro Sandbox → EKS / E2B → 原生 Firecracker，含 runc / gVisor / Kata 与 Kata 各 VMM 的同层比较
    - [AWS Lambda MicroVMs core concepts](https://docs.aws.amazon.com/lambda/latest/dg/microvms-how-it-works.html) ([Blog](https://aws.amazon.com/blogs/aws/run-isolated-sandboxes-with-full-lifecycle-control-aws-lambda-introduces-microvms/))
    - [Claude Self-Hosted Sandboxes on AWS Lambda MicroVMs](https://github.com/aws-samples/sample-lambda-microvm-claude-managed-agents)
    - [sample-multi-tenant-ai-agents-on-lambda-microvm](https://github.com/aws-samples/sample-multi-tenant-ai-agents-on-lambda-microvm) 
    - [sample-multi-tenant-openclaw-on-firecracker](https://github.com/aws-samples/sample-multi-tenant-openclaw-on-firecracker)
  - [Firecracker]
    - [hyperscale pool of AI agents on AWS — one tenant, one independent kernel, isolated by Firecracker microVMs](https://github.com/aws-samples/sample-multi-tenant-openclaw-on-firecracker/tree/gateway/)
    - [AWS Self-Hosted AI Agent Sandbox Platform](https://github.com/aws-samples/sample-aws-self-hosted-sandbox/tree/main)
  - [Bedrock AgentCore]
    - [introducing-amazon-bedrock-agentcore](https://aws.amazon.com/blogs/aws/introducing-amazon-bedrock-agentcore-securely-deploy-and-operate-ai-agents-at-any-scale/)
    - [AgentCore use case examples](ai-ml/chatgpt/agent/Agent-implement-samples.md)
    - [AgentCore LaunchPad](https://github.com/aws-samples/sample-agentcore-launchpad/tree/console-v3)
      - [使用 Launchpad 无代码端到端 Agent 开发评估闭环实战](https://catalog.us-east-1.prod.workshops.aws/workshops/3f18b2a3-fe79-4559-9efd-7c627088f601/zh-CN)
      - [SA personal Workshop](https://yourlin.github.io/agent-dlc-workshop/)
    - [New in Amazon Bedrock AgentCore: Build agents with broader knowledge and continuous learning](https://aws.amazon.com/blogs/machine-learning/new-in-amazon-bedrock-agentcore-build-agents-with-broader-knowledge-and-continuous-learning/)
    - [Agent Core Hands on Lab]
      - [QuickStart](ai-ml/chatgpt/agent/bedrock_agentcore/quickstart/amazon-bedrock-agentcore-quickstart-key-components.md)
        - Above quick start based on [sample-strands-in-5-minutes bedrock-agentcore-integration](https://github.com/aws-samples/sample-strands-in-5-minutes)
        - [bedrock-agentcore-samples](https://github.com/awslabs/amazon-bedrock-agentcore-samples/)
      - [Deep Dive](ai-ml/chatgpt/agent/bedrock_agentcore/deepdive/amazon-bedrock-agentcore-deepdive.md)
        - Above Deep Dive based on [Diving Deep into Bedrock AgentCore](https://catalog.workshops.aws/agentcore-deep-dive/zh-CN)
        - [Global Deep Dive workshop including Runtime V2](https://catalog.workshops.aws/agentcore-deep-dive/en-US/10-feature-deep-dive/11-harness)
    - [Migrate to AgentCore]
      - [将 Dify 工作流 运行至 Amazon Bedrock AgentCore 的实践与验证](https://aws.amazon.com/cn/blogs/china/amazon-bedrock-agentcore-practice-validation/)
      - [Migrate agentic workloads to Amazon Bedrock AgentCore](https://aws.amazon.com/blogs/machine-learning/migrate-agentic-workloads-to-amazon-bedrock-agentcore/)
      - [Modernize your applications using Amazon Bedrock AgentCore Gateway and Kiro powers](https://aws.amazon.com/tr/blogs/migration-and-modernization/modernize-your-applications-using-amazon-bedrock-agentcore-gateway-and-kiro-powers/)
      - [Amazon Bedrock AgentCore vs 阿里 AgentCore：一体化全栈 vs 多平台拼接](ai-ml/chatgpt/agent/bedrock_agentcore/AgentCore_vs_Ali_AgentCore.html) - 定位、客户画像、架构对比、五大优势与按需推荐（基于截至 2026-10-31 的公开信息）
    - [AgentCore Runtime](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/agents-tools-runtime.html)
      - [Architecture patterns for fast session startup on Amazon Bedrock AgentCore runtime](https://aws.amazon.com/blogs/machine-learning/architecture-patterns-for-fast-session-startup-on-amazon-bedrock-agentcore-runtime/)
    - [Introducing Amazon Bedrock AgentCore Identity: Securing agentic AI at scale](https://aws.amazon.com/blogs/machine-learning/introducing-amazon-bedrock-agentcore-identity-securing-agentic-ai-at-scale/)
      - 2-legged vs 3-legged OAuth:
        - 2-legged OAuth (2LO) — no end user involved. Two parties: the client (your agent) and the authorization server, authenticating as itself — typically client_credentials grant. This is M2M (machine-to-machine) auth: the agent proves its own identity, not a human's.
        - 3-legged OAuth (3LO) — three parties: the end user, your agent (client), and the authorization server. The agent gets a token scoped to and delegated by that specific user, and acts on their behalf. This is the authorization_code grant. The Google Calendar and GitHub outbound-auth exercises are 3-legged — the human has to click "Allow" once.
      - On-Behalf-Of (OBO)
        - Cross App Access (XAA): AI agent securely calls another application's API on behalf of a signed-in user, brokered by Okta using Cross App Access (XAA) — the Identity Assertion JWT Authorization Grant.
        - [AgentCore Identity 新增 On-Behalf-Of (OBO) Token Exchange — 多 Agent 链路中代表用户访问下游服务，无需对每个资源单独做 consent flow](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/on-behalf-of-token-exchange.html)
      - Backend For Frontend (BFF) — a thin server-side web app that sits between the human's browser and everything else (your agent's Runtime, Gateway, APIs). It's not an OAuth term per se, but a web-architecture pattern.
        - a FastAPI BFF that runs the consent-portal UI, handles the Entra ID/Okta sign-in (OIDC + PKCE), and holds the resulting tokens server-side (never exposing them to the browser) before calling the agent on Runtime → Gateway → GitHub MCP server.
    - [Introducing Amazon Bedrock AgentCore Gateway: Transforming enterprise AI agent tool development](https://aws.amazon.com/blogs/machine-learning/introducing-amazon-bedrock-agentcore-gateway-transforming-enterprise-ai-agent-tool-development/)
      - [AgentCore Gateway × Responses API 服务端工具执行](https://aws.amazon.com/about-aws/whats-new/2026/02/amazon-bedrock-server-side-tool-execution-agentcore-gateway/)
      - [Introducing Web Search on Amazon Bedrock AgentCore](https://aws.amazon.com/blogs/machine-learning/introducing-web-search-on-amazon-bedrock-agentcore/)
      - [agentcore web search mcp for other agent](https://github.com/aws-samples/sample-bedrock-api-proxy/blob/main/agentcore-search-mcp/INSTALL_FOR_AGENTS.md)
      - [agentcore web search benchmark](https://amzn-chn.feishu.cn/drive/folder/HI6xf0N3pleNC1df0OdcRTb9nVW?from=from_copylink)
      - [AgentCore Gateway + Identity：端到端传递终端用户的 OIDC 身份（token exchange）](https://github.com/aws-samples/sample-agentcore-oidc-token-exchange)
    - [Amazon Bedrock AgentCore Memory: Building context-aware agents](https://aws.amazon.com/blogs/machine-learning/amazon-bedrock-agentcore-memory-building-context-aware-agents/)
      - [Building smart agent - AgentCore Long-Term memory deep dive](https://aws.amazon.com/blogs/machine-learning/building-smarter-ai-agents-agentcore-long-term-memory-deep-dive/)
      - [存之有序，治之有矩 - Agent 记忆系统的工程实践与演进](https://aws.amazon.com/cn/blogs/china/agent-system-engineering-practice/)
      - [相得益彰：Mem0 记忆框架与亚马逊云科技的企业级 AI 实践](https://aws.amazon.com/cn/blogs/china/complementary-strengths-mem0-memory-framework-and-amazon-cloud-technologys-enterprise-level-ai-practices/)
      - [AgentCore Memory 亚马逊云科技的托管记忆解决方案](https://aws.amazon.com/cn/blogs/china/amazon-bedrock-agentcore-memory-amazon-cloud-technologys-managed-memory-solution/)
      - [customerized Memory strategy](https://github.com/qingyuan18/demo_memory_customerized_strategy)
    - [Agent 治理三件套：Bedrock Guardrails、AgentCore Policy 与 AWS Greenlight](ai-ml/governance/AI-Agent-Governance-overview.md) - 三者分别管文本安不安全、工具调用能不能执行、规则怎么写并证明；能力、对比、开发与运行各阶段解决的问题、如何配合，以及基于同一个退款客服 Agent 场景的三个真实 demo 和踩坑
      - [Bedrock Guardrails 实测](ai-ml/governance/guardrails-demo/README.md) - 38 例拦截矩阵（漏报 0、误报 1）、`InvokeGuardrailChecks` 评分、Agent 循环里 Converse 原生 guardrail 看不到工具结果、"Guardrails 不是授权控制"的反例、异步流式泄漏等 13 个坑
      - [Policy in AgentCore 实测](ai-ml/governance/agentcore-policy-demo/README.md) - 默认拒绝、Cedar 金额上限、Dogwood 时序审批、Guardrails 条件、LOG_ONLY 到 ENFORCE、绕过 Gateway 的检查、gateway 延迟开销，以及 23 个坑和响应形态表
      - [AWS Greenlight（预览）实测](ai-ml/governance/greenlight-demo/README.md) - 在临时 EC2 上用 Claude Code 驱动：9 条策略、17 条不可执行要求、log only 到 enforce 的前后对比、回滚，以及无头模式不可行、示例 README 高估效果等坑
    - [Amazon Bedrock AgentCore Policy](https://aws.amazon.com/blogs/machine-learning/secure-ai-agents-with-policy-in-amazon-bedrock-agentcore/)
      - [Amazon Bedrock AgentCore adds quality evaluations and policy controls for deploying trusted AI agents](https://aws.amazon.com/blogs/aws/amazon-bedrock-agentcore-adds-quality-evaluations-and-policy-controls-for-deploying-trusted-ai-agents/)
      - [Amazon Bedrock AgentCore now supports Bedrock Guardrails in policy](https://aws.amazon.com/about-aws/whats-new/2026/06/amazon-bedrock-agentcore-policy-guardrails-generally-available/)
      - [Securing AI agents with temporal policies in Amazon Bedrock AgentCore](https://aws.amazon.com/blogs/machine-learning/securing-ai-agents-with-temporal-policies-in-amazon-bedrock-agentcore/)
    - [AWS Greenlight (Preview)](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-greenlight-preview/)
      - [What is AWS Greenlight for Agents?](https://docs.aws.amazon.com/greenlight/latest/userguide/what-is-greenlight.html)
      - [AWS builds for more ambitious agents](https://aws.amazon.com/blogs/aws/aws-builds-for-more-ambitious-agents/)
    - [Amazon Bedrock AgentCore Evaluation & Optimization](https://aws.github.io/bedrock-agentcore-starter-toolkit/user-guide/evaluation/quickstart.html)
      - [AgentCore introduces new optimization capabilities to continuously improve agents in production](https://aws.amazon.com/about-aws/whats-new/2026/06/amazon-bedrock-agentcore-new-optimization-capabilities/)
      - [Eval-First: 基于 AgentCore 构建企业级 Agent](https://catalog.us-east-1.prod.workshops.aws/workshops/bdb5c2fd-86cc-4a86-b55f-fbc2a81c001a/zh-CN)
        - [Eval-First: Building Enterprise Agents with AgentCore](https://github.com/aws-samples/sample-eval-first-building-enterprise-agents-with-agentcore/blob/main/README.zh-CN.md)
      - [企业智能体之旅：为什么评估（Evaluation）是一切的起点](https://aws.amazon.com/cn/blogs/china/part-1-enterprise-intelligent-why-evaluation/?p=bl_ar_l=1)
      - [企业智能体之旅: 评估企业级智能体：从原型验证到生产就绪](https://aws.amazon.com/cn/blogs/china/part-2-enterprise-intelligent-validation/?p=bl_ar_l=1)
      - [企业智能体之旅: 如何在亚马逊云科技上构建企业级智能体](https://aws.amazon.com/cn/blogs/china/part-3-how-to-build-enterprise-intelligent/?p=bl_ar_l=2)
      - [From Prototype to Production with AWS - Agentic AI Evaluation and Observability](https://catalog.us-east-1.prod.workshops.aws/workshops/927fb19e-6733-4986-904c-3e63b28c21e7/en-US)
    - [AgentCore in Practice]
      - [使用Amazon Bedrock + 自建ECS Docker Sandbox实现Agent 程序化工具调用Programmatic Tool Calling](https://aws.amazon.com/cn/blogs/china/programmatic-tool-calling-agent-using-bedrock-and-ecs-docker-sandbox/)
      - [深入 AgentCore：从 Playwright 到Agent，玩转 Browser Tool 网页自动化](https://mp.weixin.qq.com/s/fF3Zwf8APdTXEE9pVhBqvg)
      - [Building Agentic Applications with Claude Agent SDK and Amazon Bedrock AgentCore](https://catalog.us-east-1.prod.workshops.aws/workshops/2ab3895e-8b7c-4f5c-b0c7-8597d6954290/en-US/introduction)
      - [agentcore-hackathon](https://github.com/Kathy-PJ/ci-agentcore-hackathon/tree/main)
      - [AgentCore GUI Studio](https://github.com/ahwing/agentcore-studio) ([Demo](https://tfpmpe539f.us-east-1.awsapprunner.com/) demo/0bdf9c2fb357591db21e2ce9)
      - [lark-mcp-on-agentcore](https://github.com/aws-samples/sample-lark-mcp-on-agentcore)
      - [IM MCP on AgentCore](https://github.com/keithyt06/sample-gcr-im-mcp-on-agentcore/blob/main/README.zh-CN.md)
    - [Agent Registry]
      - [https://aws.amazon.com/blogs/machine-learning/manage-agents-tools-and-skills-at-scale-with-aws-agent-registry/](https://aws.amazon.com/blogs/machine-learning/manage-agents-tools-and-skills-at-scale-with-aws-agent-registry/)
      - [AWS Agent Registry Hub](https://registry.aws.dev/hub)
    - [AgentCore in China Region]
      - [Evaluation and Optimization Alternative Solution](https://github.com/dawei008/agentgate-strands)
      - [Memeory](https://gitlab.aws.dev/mlil/strandsagent-mem0-aurorapg)

### Agent database
  - [DuckDB]
    - [MotherDuck as an AI Agent Data Layer: How to Power LLM Workflows with DuckDB and the MCP Server](https://motherduck.com/learn/motherduck-ai-agent-data-layer/)
  - [DB9](https://db9.ai/)
    - [DB9 Demo](https://github.com/liangruibupt/db9-agentcore-demo)

### AI Coding
  - [AIDLC-AIPLC-AgentDLC]
    - [AIPLC hands on](https://github.com/zoeylan/aiplc-handson)
    - [AIPLC skill](https://amzn-chn.feishu.cn/docx/NRxMdMCJAopDPCxjUDKcte1unLg)
    - [Skills For Real Engineers](https://github.com/mattpocock/skills/tree/main)
    - [AIDLC Collaborative 总结](https://aws-samples.github.io/sample-collaborative-ai-dlc/)
    - [AWS AI Coding 两年演进：从 AI 辅助开发到 Domain Brain](ai-ml/aicoding/AIDLC-AgentDLC/AWS-AI-Coding-两年演进-v2.1.html)
    - [AI-DLC Studio 团队分享](ai-ml/aicoding/AIDLC-AgentDLC/AI-DLC-Studio-分享.html) - AI-DLC 1.0 到 2.0：从「靠 AI 自觉」到「靠引擎保证」，统一的决策队列、证据与事件追溯
    - [Domain Knowledge (Brain) Driven Autonomous Flow](ai-ml/aicoding/AIDLC-AgentDLC/2026-11-05-brain-driven-autonomous-flow.html)（[合并版](ai-ml/aicoding/AIDLC-AgentDLC/2026-11-05-autonomous-flow-combined.html)）
    - [ai-for-software-engineering-on-aws](https://github.com/aws-samples/sample-ai-for-software-engineering-on-aws)
    - [AI DevFlow × AIDLC：AI 写代码之后，企业交付怎么真正变快](ai-ml/aicoding/AIDLC-AgentDLC/devflow_sharing_20261109.pptx) - 从 AI-DLC V1/V2 讲起，用 DORA 定位交付耗时，再看一次真实 MR 上的 AI 评审（commit → review → CI → release → deploy）
    - [嵌入式 AI-DLC 参考框架](https://github.com/aws-samples/sample-ai-for-software-engineering-on-aws/tree/main/samples/embedded-development)
      - [embedded-sdlc-using-zephyr-and-kiro-cli](https://github.com/aws-samples/sample-sdlc-using-kiro-and-zephyr-on-edh)
      - [AI-DLC 在嵌入式开发中的实践：普维云以 AI 驱动软硬协同研发](https://aws.amazon.com/cn/blogs/china/ai-dlc-embedding-development/)
    - [从“只念对 12.6%”到可回归验证：运用 AI-DLC 方法论，用 Kiro 构建 Web 无障碍工程闭环](https://aws.amazon.com/cn/blogs/china/validation-ai-dlc-kiro-build-web-engineering/) - RelayOps 案例：axe + Playwright + VoiceOver 实测，用 Kiro Requirements/Steering 把 a11y 问题沉淀为需求、修复与 CI 回归门禁（24 用例 20 失败 → 24/24 通过）
  - [Ontoplogy on AI Coding]
    - [GitNexus: The Zero-Server Code Intelligence Engine - GitNexus is a client-side knowledge graph creator that runs entirely in your browser.](https://github.com/abhigyanpatwari/GitNexus)
    - [CodeKB is code intelligence for your brown field repositories — search, trace, and reason about any codebase](https://w.amazon.com/bin/viewrev/CodeKB/WebHome?rev=123.1)
  - [Refactor existed code]
    - [Understand Anything](https://github.com/Egonex-AI/Understand-Anything)
    - [AI-Ready-Repo Engine — Making Any Codebase Agent-Ready AND Human-Signable](https://github.com/xg-gh-25/SwarmAI/blob/main/docs/AI-Ready-Repo-Engine-Design.md)
  - [Software Factory]
    - [CodeKB - Code understanding for the world of autonomous software factories for brownfield projects](https://github.com/awslabs/codekb)
    - [How we built a software factory with Kiro Crew to merge 1000 PRs in a week](https://kiro.dev/blog/software-factory-1000-prs/)
    - [Kiro Factory Manual](https://github.com/kirodotdev-labs/sample-kiro-factory-manual) - 把团队任务板上的事项变成已发布变更的软件工厂手册：按真实代码分诊，需要时写 spec，带测试构建，答复评审意见与 CI 失败；合并后跟踪到发布、对照遥测检查，回归或无效的再提新单。人只在需要判断的环节介入（默认是批准 spec、评审并合并 PR），其余按计划逐项运行，状态留在看板和 PR 上。用法：写一个 instance（仓库、看板、规则），渲染成 bundle，在 host 上运行；每个 worker 默认是 Kiro CLI 无头运行的编码 agent，也可换其他 harness。仓库自述为早期、不接受贡献、无编号版本，instance 需固定到某个 commit
  - [Vibe Coding 作品与提示词库]
    - [Fable List](https://fablelist.000ooo.ooo/) - 用 Claude Fable 5.2（2026-11-09 发布）做出的可直接打开的作品索引：游戏、3D 世界、网页工具、代码驱动的动画短片，以及视频演示，每条链接人工打开核验、每 12 小时更新（截至 2026-12-04：286 个在线作品、165 个视频演示、279 位作者）。38 位作者公开了自己的提示词，其余作品由站方从代码或视频反推出 210 条提示词，打包成一个 Claude Skill；创作者自报成本从约 $30（1 小时 18 分，一句提示词做出火箭游戏）到约 $2,618（通宵构建《Rome, AD 320》）。姊妹站 Opus List 收录 Claude Opus 5.5 的作品
    - [VibeFather](https://vibefather.ai/) - 1,240 个在线网站模板，每个都附上生成它的完整提示词，并标注所用模型与工具（MiniMax M4、GLM-5.4、Kimi K3.1 Pro、DeepSeek V4.1 Flash、Gemini 4 Carbon、Opus 5.5、GPT-6.1 Sol 等）；同一提示词由不同模型构建的并排对比页，以及 10 个前沿模型的「鹈鹕骑自行车」SVG 视觉基准。每个模板配 DESIGN.md 设计系统文件，可通过 Skill、MCP 或 `npx vibefather add <slug>` 在 Claude Code / Codex / Cursor 等工具里直接取用；个人非商用免费（CC BY-NC 4.0），商用与源码需 Pro
    - [桜幻想 · Sakura Fantasy](https://sakura.billpwchan.art/)（[源码](https://github.com/billpwchan/sakura-fantasy)）- AI coding 做出的 three.js 实时渲染网站：乘舟穿行日本河谷的七个场景（朝雾之濑、樱并木、朱色太鼓桥、五重塔、竹林峡、千本鸟居、御神木之湖），可切换四季、时辰与晴 / 雾 / 雨 / 暴风 / 雪天气，提供跟随、乘客、电影三种镜头，以及音效、拍照与分享
    - [awesome-design-md](https://github.com/VoltAgent/awesome-design-md) - 从真实品牌网站（Claude、OpenAI、Cursor、Hugging Face、Midjourney 等）提炼出的 DESIGN.md 合集。DESIGN.md 是给设计与编码 Agent 读的纯 Markdown 设计系统文档（颜色、字体、间距、组件、动效规则），与描述「怎么构建」的 AGENTS.md 互补；放进项目根目录后，让 Agent「照这个风格做一页」即可生成视觉一致的 UI

### Agent Harness Provider
  - [Kiro]
    - [Kiro Community](https://github.com/kiro-community/)
      - [开源 Kiroro Bot](https://github.com/kiro-community/kiroro)
    - [Amazon Q & CodeWhisperer for VS Code](https://community.aws/content/2bkRYdezub3elzHazdWWtEXqSf9/aws-toolkit-for-visual-studio-code---amazon-q-amazon-codewhisperer-and-more?lang=en)
    - [Q Developer Workshop](https://catalog.workshops.aws/q-developer/zh-CN/00-introduction)
      - [Agentic AI 帮你做应用 —— 从0到1打造自己的智能番茄钟](https://dev.amazoncloud.cn/experience/cloudlab?id=67f49364f0df324eb192e428&visitfrom=1P_aiday_0427&sc_medium=owned&sc_campaign=cloudlab&sc_channel=1P_aiday_0427)
      - [Agentic AI 帮你做应用 —— BotGroup 吵架机器人](https://catalog.us-east-1.prod.workshops.aws/workshops/dfc5ba98-7750-4e1f-ac1e-43391d3c3f97/zh-CN)
      - [Amazon Q CLI + MCP 创建 AWS 架构图](https://mp.weixin.qq.com/s/EPqJfffYRxWa2OqCb766uQ)
    - [Prompt Driven Development Workshop](https://catalog.us-east-1.prod.workshops.aws/workshops/2a43bf02-09e5-4cb0-9b86-dd61fd285808/zh-CN)
    - [Proxy gateway for Kiro API](https://github.com/jwadow/kiro-gateway)
      - [通过ACP协议，使用api调用kiro cli - 把 Kiro CLI 当作 Agent SDK：一键订阅即可构建你的Agent应用](https://aws.amazon.com/cn/blogs/china/use-kiro-cli-as-agent-sdk-build-your-agent-app-with-one-click-subscription/)
    - [配置 kiro 使用企业单点登录系统](https://mp.weixin.qq.com/s/qFiUSz0GOAIv2Ekh4aXtbA?clicktag=bar_share&scene=294&clickpos=0&from_safari=1)
      - [Kiro 通过AWS Identity Center 认证，所以实际上是 Identity Center 和企业做 SSO](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-identity-source-idp.html)
    - [Benchmarking Kiro CLI coding-agent performance and cost across multiple models, replicating the Artificial Analysis Coding Agent Index methodology](https://github.com/JoeShi/coding-agent-benchmark)
    - [Kiro 使用效能看板（kiro-usage-dashboard）](https://github.com/szipan/kiro-usage-dashboard)
  - [Kiro Crew](https://kiro.dev/crew/) ([GitHub](https://github.com/kirodotdev/kirocrew))
    - [KiroCrew introduction](https://kiro.dev/blog/introducing-kiro-crew/)
    - [Frontier engineering](https://kiro.dev/topics/frontier-engineering/)
    - [Frontier engineering teams - for manager](https://kiro.dev/topics/frontier-teams/)
  - [Claude Code]
    - [Claude3 code assistant - deprecated](https://github.com/aws-samples/bedrock-claude-codecoach)
    - [Claude Code on Amazon Bedrock: Quick Setup Guide](https://community.aws/content/2tXkZKrZzlrlu0KfH8gST5Dkppq/claude-code-on-amazon-bedrock-quick-setup-guide?lang=en)
      - [claudecode-bedrock-proxy for prompt cache](https://github.com/KevinZhao/claudecode-bedrock-proxy)
    - [autoresearch 方法，把 skill 通过率从 50% 提到了 90%](https://mp.weixin.qq.com/s/ourgjuzpj6uJb3W73c6Y-g)
    - [Claude Code Demo for LS_HC Enterprise customer](https://w0yne.github.io/smile-corp-ai-demo-ways-of-working-sharing/1)
    - [Everything claude code](https://github.com/affaan-m/everything-claude-code/blob/main/README.zh-CN.md)
    - [我给 Claude Code 做了个 AI 硬件监工 - claude-desktop-buddy M5 Paper Buddy](https://mp.weixin.qq.com/s/l05ETEEFnEYOdJqiiyT9HQ)
    - [Claude Code Security Reviewer](https://github.com/anthropics/claude-code-security-review)
    - [cc-connect Bridge AI Agents to Chat Platform with ACP](https://github.com/chenhg5/cc-connect)
    - [Remote Claude Control by Feishu and Tmux](https://github.com/w0yne/remote-claude-control)
    - [A field guide to Claude Fable 5: Finding your unknowns](https://claude.com/blog/a-field-guide-to-claude-fable-finding-your-unknowns)
    - [Building agents: When to fold subagents into your main agent loop](https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop)
      - 上下文膨胀导致性能下降：单个 Agent 循环因上下文过长，出现了可测量的性能衰退。
      - 高并发且上下文独立：多个任务需要并行处理，且每个任务只需要一个用完即弃的全新上下文窗口。
      - 工具过载或指令冲突：单个 Agent 难以在海量工具中做出正确选择，或者系统提示词中的指令开始相互打架。
    - [pstack - skill for ship high quality code and fearless parallelism](https://github.com/cursor/plugins/tree/main/pstack)
    - [mattpocock SKILL - real engineering - not vibe coding](https://github.com/mattpocock/skills)
  - [Codex and Cursor]
    - [在智能体优先的世界中利用 Codex](https://openai.com/zh-Hans-CN/index/harness-engineering/)
  - [Remote agent runner]
    - [Run Claude Code, Codex, and any other coding agent in parallel, each in its own worktree. Terminals, diffs, a browser, and a CLI, in one app built for agents](https://www.onorca.dev/)
  - [GenDev for SRE - AIOPs Agent or SRE Agent]
    - [AI 云运维入门](https://catalog.us-east-1.prod.workshops.aws/workshops/449f939b-3480-44eb-a864-6abe94d03b82/zh-CN)
    - [The open source AIOps and Alert platform](https://www.keephq.dev/)
      - [FSI - 维信金科 SRE Agent](https://aws.amazon.com/cn/solutions/case-studies/vcredit/)
      - [AI Ops Sample](https://amzn-chn.feishu.cn/wiki/BYmAwDtnWiOfqak9y51cbvrHn1g)
    - [BMW genai-assistant agent for Infra optimization](https://aws.amazon.com/cn/blogs/industries/bmw-group-develops-a-genai-assistant-to-accelerate-infrastructure-optimization-on-aws/)
    - [K8S GPT with bedrock practice](https://aws.amazon.com/blogs/machine-learning/use-k8sgpt-and-amazon-bedrock-for-simplified-kubernetes-cluster-maintenance/)
    - [低成本RDS/Aurora MySQL审计日志管理方案](https://github.com/aws-samples/sample-rds-mysql-audit-serverless-solution)
  - [SDE Agent and DevOps Agent]
    - [MultiAgent - ChatDev on Claude 3 一句话实现一个软件需求](https://mp.weixin.qq.com/s/2abckTrOJ0yHap9KaRmC0g?poc_token=HP1aaGajxZFbzHee6Im6R_NVDMmJEKGHLB-rcEa7)
    - [SWE-agent turns LMs (e.g. GPT-4) into software engineering agents](https://github.com/princeton-nlp/SWE-agent)
    - [在 EKS 上部署 Outline Wiki，集成完整的可观测性方案（Prometheus + Grafana + OpenSearch）以及 AWS DevOps Agent。包含飞书通知和故障注入脚本，用于现场演示场景](https://github.com/JoeShi/devops-agent-demo)
    - [DevOps Agent exposed as ACP and MCP](https://docs.aws.amazon.com/devopsagent/latest/userguide/working-with-devops-agent-interfacing-with-the-devops-agent.html)
    - [把 AWS DevOps Agent 连接到部署在 EKS 上的自建 MCP Server，通过 VPC Lattice Private Connection 在私网完成 AWS 中国区以及其他云的管理](https://github.com/warren830/aws-devops-agent)
    - [将阿里云 云效（Yunxiao） 官方 MCP server，以容器形式托管到 Amazon Bedrock AgentCore Runtime，对外暴露为一个受 IAM/SigV4 保护的远程 MCP 端点，供 AWS DevOps Agent 等 MCP 客户端调用](https://github.com/keithyt06/aliyun-yunxiao-mcp-agentcore)
    - [AWS DevOps Agent adds release management capabilities](https://aws.amazon.com/blogs/aws/aws-devops-agent-adds-release-management-capabilities-to-assess-code-changes-before-production-preview/)
    - [Automated network incident response with AWS DevOps Agent with SNS and Lambda](https://aws.amazon.com/blogs/networking-and-content-delivery/automated-network-incident-response-with-aws-devops-agent/)

### OpenClaw
  - [Tech Parts]
    - [openclaw github](https://github.com/openclaw/openclaw)
    - [openclaw 在 aws 快速搭建和配置](ai-ml/chatgpt/agent/openclaw/OpenClawOnAWS.md)
    - [openclaw - skills](https://github.com/VoltAgent/awesome-moltbot-skills)
    - [openclaw 接入飞书](https://mp.weixin.qq.com/s/_i1fgNbeDrBR5wurEmJf0A)
      - [OpenClaw 飞书文档自动分享指南](https://amzn-chn.feishu.cn/docx/JZFLdYKsDoRqJNxVCLOcTpdGnzd)
    - [用OpenClaw快速创造一个Kiro CLI Bot](https://mp.weixin.qq.com/s/WQI8FBdon7WXVpQh16wRdA)
    - [Openclaw cost saving](ai-ml/chatgpt/agent/openclaw/Openclaw_cost_saving.md)
      - [如何优化 OpenClaw的Token 使用](https://mp.weixin.qq.com/s/lyYHme7Dwhv1tJQ-r4wMSg)
  - [Business Part]
    - [傅盛龙虾养成日记PPT](https://mp.weixin.qq.com/s/iMw0NfBsLjwf4A_XILp1yA)
    - [Awesome OpenClaw Use Cases](https://github.com/hesamsheikh/awesome-openclaw-usecases)
    - [openclaw use cases in ecommerce - per-Pod per openclaw, 用 per-tenant Pod 做隔离](https://aws.amazon.com/cn/blogs/china/exploring-openclaw-use-cases-in-ecommerce-platforms/)
  - [Digital Employee]
    - [junior](https://junior.so/)
    - [moxt](https://moxt.ai/)
    - [kirocrew](https://kiro.dev/blog/introducing-kiro-crew/)
    - [ABE - AI 后端工程师](https://appcts-eu.gofoexpress.com/api/v1/content/app_9961d922d82291/html-62eb8921eddd/?share_link_id=7f8KqA7K1tp_D_OsvYxOK6PRk8-TDz0E)

### Digital Human Agent
  - [Frontier Agent]
    - [introducing-openai-frontier](https://openai.com/index/introducing-openai-frontier/)
  - [Multica]
    - [Introduce Maltica](https://github.com/multica-ai/multica/blob/main/README.zh.md)
    - [Running the full development lifecycle AIDLC 2.0 on the Multica collaboration platform](https://catalog.us-east-1.prod.workshops.aws/workshops/fbe8bbf3-cb44-4da1-b8a1-6f8fbd82a584/en-US)
  - [qoderwake](https://qoder.cn/qoderwake)
## GPU and Acceleration Chips
### GPU 上线部署
  - [GPU Onboarding 知识中枢](https://tiny.amazon.com/18klxjenl/GPUKnowledgeHub)
  - [GPU on EKS](https://github.com/aws-samples/sample-eks-enterprise-quickstart)
### G 系列 GPU
  - [How to build Graphics Workstation on Amazon EC2 G4 Instances](EC2/graphics-remote-desktop/Windows-Graphics-Workstation-on-Amazon-EC2.md)
  - [Deploying Unreal Engine Pixel Streaming Server on EC2](https://github.com/aws-samples/deploying-unreal-engine-pixel-streaming-server-on-ec2)
### P 系列 GPU

### GPU 性能
  - [GPU Perf - LLM GPU推理性能可视化平台](https://github.com/yytdfc/llm-performance-viz)
  - [Chip and Morta - AWS Chip Strategy](https://www.airealist.ai/p/chip-and-mortar)
  - [GPU 四卡对比：H20 96GB vs H20 141GB vs RTX PRO 6000D vs RTX PRO 5500](EC2/GPU/GPU%20四卡对比.html) - 四款中国区可用 GPU 的规格与适用场景对比
  - [RTX PRO 6000D 部署 DeepSeek-V4.1-Flash：长上下文性能与业务选型](EC2/GPU/RTXPro6000D-DS4.1Flash-performance-guide.html) - 105 格性能矩阵（共享前缀热读、独立冷读、持续冷读），按业务场景换算首字等待与并发准入参数
#### 推理加速 Inference Accleration
  - [PD Prefill and Decode 分离的推理加速](https://mp.weixin.qq.com/s/sQdO0z4hnptJs2_zSCn1Rg?scene=334)
  - [GPU infra as Skills: Claude Code Skills for deploying LLMs on AWS GPU](https://github.com/yuhuiaws/ML-study/tree/main/%E7%94%9F%E6%88%90%E5%BC%8FAI/Claude-code-Skills)
  - [kimi-k3-sglang](https://github.com/whn09/kimi-k3-sglang)
  - [基于SGLang的大模型推理实践——从benchmark方法论到部署方案选型与调优](https://aws.amazon.com/cn/blogs/china/based-on-sglang-large-model-inference-practice/)
    - 
### GPU 网络
  - [NCCL - 负责让多块 GPU（单机或跨机）高效地交换数据, 实现集合通信（Collective Communication）](https://developer.nvidia.com/nccl)
    - MoE 模型的专家路由:All-to-All, 每块 GPU 向其他每块 GPU 发送不同的数据

### GPU 虚拟化
  - [Nvidia MIG]
    - [基于 MIG 技术在 Amazon SageMaker HyperPod 上实现 GPU 虚拟化](https://aws.amazon.com/cn/blogs/china/gpu-virtualization-using-mig-technology-on-amazon-sagemaker-hyperpod/)
    - [Maximizing GPU utilization with NVIDIA’s Multi-Instance GPU (MIG) on Amazon EKS: Running more pods per GPU for enhanced performance](https://aws.amazon.com/blogs/containers/maximizing-gpu-utilization-with-nvidias-multi-instance-gpu-mig-on-amazon-eks-running-more-pods-per-gpu-for-enhanced-performance/)
    - [Maximizing GPU Utilization using NVIDIA Run:ai in Amazon EKS](https://aws.amazon.com/blogs/containers/maximizing-gpu-utilization-using-nvidia-runai-in-amazon-eks/)
    - [Maximizing GPU Utilization with NVIDIA MIG on Amazon EKS](https://medium.com/@farrukh.mustafa/maximizing-gpu-utilization-with-nvidia-mig-on-amazon-eks-c1a488641d99)
  - [Project-HAMi - Heterogeneous AI Computing Virtualization Middleware](https://github.com/Project-HAMi/HAMi)
    - [Virtualizing Any GPU on AWS with HAMi: Free Memory Isolation](https://dynamia.ai/blog/aws)

### Trainium
  - [Trainium3SR](https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip)
  
## Cost
本地笔记按类型整理在 [cost](cost/README.md)：cost-analysis / pricing。

### Cost analysis and pricing
- [Simple generate a report using the AWS Cost Explorer API](cost/cost-analysis/cost-expoler-api.md)

- [Cost and Usage Report analysis](cost/cost-analysis/analysis-cost-usage-report.md)

- [Price Calculator](https://calculator.aws/#/estimate)

- [Price List API](cost/pricing/price-list-api.md)

- [Get the spot instance price](EC2/capacity-and-pricing/How-to-Get-Spot-Price.md)

- [Cloud Intelligence Dashboards](https://www.wellarchitectedlabs.com/cost/200_labs/200_cloud_intelligence/) ([GitHub](https://github.com/aws-samples/aws-cudos-framework-deployment))
- [Cloud Intelligence Dashboards in China](https://aws.amazon.com/cn/blogs/china/visualizing-cloud-resource-costs-and-usage-based-on-grafana/)
### Network cost
- [AWS China region network cost details](https://github.com/nwcdlabs/aws-region-info)

- [Networking calculator](https://netcalc.solution-architecture.aws.a2z.com/)

- [How to calculate data transfor cost on AWS](https://github.com/weiping-bj/Data-Transfer-Cost-on-AWS)

- [Understanding AWS Direct Connect multi-account pricing](https://aws.amazon.com/blogs/networking-and-content-delivery/understanding-aws-direct-connect-multi-account-pricing/)

- [Data transfer costs for common architectures](https://aws.amazon.com/cn/blogs/architecture/overview-of-data-transfer-costs-for-common-architectures/)

### Tagging
- [Tagging when instance and object created]
  - [Automatically Tag AWS EC2 Instances and Volumes](https://www.doit-intl.com/automatically-tag-aws-ec2-instances-and-volumes/) [Similar solution](https://medium.com/awsblogs/tag-ec2-instance-with-the-user-who-created-it-99ddedb223a8)
  - [S3 Object Tagging 以及怎么管理Tagging](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-tagging.html)
  - [用S3 Batch Operation 批量对已有对象打标签](https://aws.amazon.com/blogs/storage/adding-and-removing-object-tags-with-s3-batch-operations/)
  - [写程序基于我们的SDK去打Tag](https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging-managing.html)
  - [基于S3 upload Event 触发lambda去对新的对象打标签](https://docs.aws.amazon.com/AWSJavaScriptSDK/latest/AWS/S3.html#putObjectTagging-property)

- [Tagging AWS resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html)

### Sustainability
- [Customer Carbon Footprint Tool](https://aws.amazon.com/cn/blogs/china/new-customer-carbon-footprint-tool/)

## Computing
### EC2
本地笔记按类型整理在 [EC2](EC2/README.md)：graphics-remote-desktop / networking / instance-operations / capacity-and-pricing / hpc-and-enclaves。

- [Linux Daily usage]
  - [How to connect to Linux EC2 via NICE DCV Client](EC2/graphics-remote-desktop/Linux-NICE-DCV-Servers-on-Amazon-EC2.md)
    - [install GUI (graphical desktop) on Amazon EC2 instances running Ubuntu Linux](https://repost.aws/articles/ARJtZxRiOURwWI2qSWjl4AaQ/how-do-i-install-gui-graphical-desktop-on-amazon-ec2-instances-running-ubuntu-linux)
  - [Amazon Linux how to support chinese](EC2/instance-operations/Amazon-Linux-AMI-support-chinese.md)
  - [Upgrade-C4-CentOS-instance-to-C5-instance](EC2/instance-operations/Upgrade-C4-CentOS-instance-to-C5-instance.md)


- [Performance]
  - [4 vCPU 实例达成 100 万 JSON API 请求/秒的优化实践](https://aws.amazon.com/cn/blogs/china/optimization-practice-of-achieving-1-million-json-api-requests-second-with-4-vcpu-instances/)
  

- [Windows Daily usage]
  - [How to connect to Windows EC2 via NICE DCV Client](EC2/graphics-remote-desktop/Windows-NICE-DCV-Servers-on-Amazon-EC2.md)
  - [Amazon EC2 針對 Windows Server 2012/R2 EOL](https://aws.amazon.com/tw/events/taiwan/techblogs/Amazon-EC2-end-of-support-guidelines-for-Windows-server/)

- [Network of EC2]
  - [Python code attach EC2 EIP](https://boto3.amazonaws.com/v1/documentation/api/latest/guide/ec2-example-elastic-ip-addresses.html)
  - [EC2 network performance](EC2/networking/EC2_Networking_performance.md)
  - [How to get the IP address under my account](EC2/networking/Get-all-IP.md)
  - [How can I connect to my Amazon EC2 instance if I lost my SSH key pair after its initial launch](https://aws.amazon.com/premiumsupport/knowledge-center/user-data-replace-key-pair-ec2/)
  - [Keep EC2 primary private IP for a 'new' instance](EC2/networking/Keep_EC2_primary_private_IP.md)

- [Graviton]
  - [Graviton 2 workshop](https://graviton2-workshop.workshop.aws/) ([GitHub](https://github.com/aws-samples/graviton2-workshop))
  - [AWS Workshop - Graviton2 China](http://graviton2-workshop.s3-website.cn-northwest-1.amazonaws.com.cn/1.basics.html)
  - [porting-advisor-for-graviton](https://github.com/aws/porting-advisor-for-graviton)
    - [sample blog](https://aws.amazon.com/cn/blogs/compute/using-porting-advisor-for-graviton/)
  - [AWS Graviton2-based services](https://github.com/aws/aws-graviton-getting-started)
  - [3rd party](https://github.com/aws/aws-graviton-getting-started/blob/main/isv.md)
  - [container](https://github.com/aws/aws-graviton-getting-started/blob/main/containers.md)
  - [GRAVITON2 电商独立站](https://graviton2.awspsa.com/)
  - [Porting Advisor for Graviton](https://github.com/aws/porting-advisor-for-graviton)
  - [AWS Graviton4 加速 Apache APISIX 消息处理](https://aws.amazon.com/cn/blogs/china/aws-graviton4-accelerates-apache-apisix-message-processing/)
  - [Q CLI for Aurora Graviton4 upgrade](https://aws.amazon.com/cn/blogs/china/q-cli-helps-intsig-achieve-aurora-upgrade-and-operations/)
  - [Graviton 官方有个 Kiro Power 做兼容性扫描和出报告](https://github.com/kirodotdev/powers/tree/main/aws-graviton-migration)

- [Operation]
  - [Change EC2 Time-Zone](EC2/instance-operations/Change-TimeZone.md)
  - [How can I set up a CloudWatch alarm to automatically recover my EC2 instance?](https://aws.amazon.com/premiumsupport/knowledge-center/automatic-recovery-ec2-cloudwatch/)
  - [Move EC2 instance to other AZ](https://aws.amazon.com/cn/premiumsupport/knowledge-center/move-ec2-instance/)
  - [Best practices for handling EC2 Spot Instance interruptions](https://aws.amazon.com/blogs/compute/best-practices-for-handling-ec2-spot-instance-interruptions/)
  - [How to share the EC2 AMI](EC2/instance-operations/How-to-share-ami.md)
  - [Copy AMI from global to China](https://github.com/zhiyanliu/aws-cp-ww-ami-to-cn)
  - [How to handle EC2 detected degradation](https://aws.amazon.com/premiumsupport/knowledge-center/ec2-linux-degraded-hardware/)
  - [Check if a reboot is required after installing Linux updates](EC2/instance-operations/Does_instance_need_restart_for_upgrade.md)

- [Nitro]
  - [在 AWS Nitro Enclaves 中运行传统 Web 应用迁移实践](https://aws.amazon.com/cn/blogs/china/running-traditional-web-application-migration-practices-in-aws-nitro-enclaves/)
  - [Introduce the nitro-enclaves](EC2/hpc-and-enclaves/nitro-enclaves.md)
  - [AWS Nitro Isolation Engine: Formally verifying the hypervisor in the AWS Nitro System](https://aws.amazon.com/blogs/compute/aws-nitro-isolation-engine-formally-verifying-the-hypervisor-in-the-aws-nitro-system/)
  
### HPC
- [Running CFD on AWS Parrell cluster](https://cfd-on-pcluster.workshop.aws/)

- [AWS Batch Getting Start demo](analytics/batch-get-start)

- [Orchestrating high performance computing with AWS Step Functions and AWS Batch](https://aws.amazon.com/cn/blogs/compute/orchestrating-high-performance-computing-with-aws-step-functions-and-aws-batch/)

- [NICE DCV]
  - [NICE DCV Guide](https://docs.aws.amazon.com/dcv/latest/adminguide/what-is-dcv.html)
  - [NICE DCV Connection Gateway - enables users to access a fleet of NICE DCV servers through a single access point to a LAN or VPC](https://docs.aws.amazon.com/dcv/latest/gw-admin/what-is-gw.html)
  - [NICE DCV Session Manager - the Agents, a Broker and API that makes it easy to build front-end applications that programmatically create and manage the lifecycle of NICE DCV sessions across a fleet of NICE DCV servers](https://docs.aws.amazon.com/dcv/latest/sm-admin/what-is-sm.html)
  - [amazon-dcv 2024 launched](https://aws.amazon.com/blogs/aws/nice-desktop-cloud-visualization-dcv-is-now-amazon-dcv/)

- SOCA
  - [SOCA 帮助半导体企业快速启动 EDA 云上部署](https://aws.amazon.com/cn/blogs/china/scaling-eda-workloads-using-scale-out-computing-on-aws/)
  - [Research and Engineering Studio on AWS](https://aws.amazon.com/blogs/hpc/new-research-and-engineering-studio-on-aws/)
## Analytics
### High Level Data Engineering and Data Analytics
- [AWS Data Engineering Day Workshop](https://aws-dataengineering-day.workshop.aws/100-introduction.html)
  - [Chinese version](https://catalog.us-east-1.prod.workshops.aws/workshops/976050cc-0606-4b23-b49f-ca7b8ac4b153/zh-CN/100-introduction)

- [数据分析的技术源流](https://aws.amazon.com/cn/blogs/china/the-technical-origin-of-data-analysis/)

- [Analytics Reference Architecture](https://aws-samples.github.io/aws-analytics-reference-architecture/)

- [Data Science on AWS - Quick Start Workshop](https://github.com/data-science-on-aws/workshop)

- [Build a Lake House Architecture on AWS](https://aws.amazon.com/cn/blogs/big-data/build-a-lake-house-architecture-on-aws/)
- [Modern Data Lakehouse Medallion Architecture on AWS with Iceberg Tables](https://catalog.us-east-1.prod.workshops.aws/workshops/892f91c3-7710-4938-9ec7-349d80d2e9dd/en-US)

- [Harness the power of your data with AWS Analytics with Lake House](https://aws.amazon.com/cn/blogs/big-data/harness-the-power-of-your-data-with-aws-analytics/)

- [Serverless Data Lake Workshop](https://serverless-data-lake-immersionday.workshop.aws/en/introduction.html)

- [Serverless Data Lake Framework WORKSHOP](https://sdlf.workshop.aws/en/)

- [敦煌网集团大数据上云实践](https://aws.amazon.com/cn/blogs/china/dhgate-group-big-data-cloud-practice/)

- [解密Data Fabric的核心技术 – 数据虚拟化 - Data Virtualization](https://aws.amazon.com/cn/blogs/china/demystifying-the-core-technology-of-data-weaving-data-virtualization/)
  - [Data Fabric and Data Mesh 区别](https://zhuanlan.zhihu.com/p/608431096)
- [Volkswagen streamlined access to data across multiple data lakes using Amazon DataZone](https://aws.amazon.com/blogs/big-data/how-volkswagen-streamlined-access-to-data-across-multiple-data-lakes-using-amazon-datazone-part-1/)
  
### Data integration service: Glue
- [ETL]
  - [Quick demo for Glue ETL + Athena + Superset BI](https://github.com/liangruibupt/covid_19_report_end2end_analytics)
  - [Glue ETL for kinesis / Kafka and RDS MySQL](https://github.com/liangruibupt/glue-streaming-etl-demo)
  - [Update and Insert (upsert) Data from AWS Glue](https://towardsdatascience.com/update-and-insert-upsert-data-from-aws-glue-698ac582e562)
  - [Introducing PII data identification and handling using AWS Glue DataBrew](https://aws.amazon.com/blogs/big-data/introducing-pii-data-identification-and-handling-using-aws-glue-databrew/)
  - [Best practices to scale Apache Spark jobs and partition data with AWS Glue](https://aws.amazon.com/blogs/big-data/best-practices-to-scale-apache-spark-jobs-and-partition-data-with-aws-glue/)
  - [monitor optimize cost glue spark](https://aws.amazon.com/blogs/big-data/monitor-optimize-cost-glue-spark/)
  
- [Glue Crawler]
  - [Glue Crawler handle the CSV contains quote string](analytics/Glue-Quote-String-Crawler.md)

- [Glue Workshop](analytics/glue-workshop)
  - [Building Python modules for Spark ETL workloads using AWS Glue](analytics/glue-workshop/Glue_with_python_module.md)

- [Workflow]
  - [Build, Migrate, and Modernize Data Pipelines with AWS Glue 6.0](https://catalog.us-east-1.prod.workshops.aws/workshops/5abee77b-f68b-464c-a10c-fa08220dcc06/en-US)
  - [Amazon Glue ETL 作业调度工具选型初探](https://aws.amazon.com/cn/blogs/china/preliminary-study-on-selection-of-aws-glue-scheduling-tool/)
  - [Airflow and Glue workflow](https://github.com/yizhizoe/airflow_glue_poc)
  - [Deploy an AWS Glue job with an AWS CodePipeline CI/CD pipeline](https://docs.aws.amazon.com/prescriptive-guidance/latest/patterns/deploy-an-aws-glue-job-with-an-aws-codepipeline-ci-cd-pipeline.htmlhttps://docs.aws.amazon.com/prescriptive-guidance/latest/patterns/deploy-an-aws-glue-job-with-an-aws-codepipeline-ci-cd-pipeline.html)
  - [How to unit test and deploy AWS Glue jobs using AWS CodePipeline](https://aws.amazon.com/blogs/devops/how-to-unit-test-and-deploy-aws-glue-jobs-using-aws-codepipeline/)

- [Catalogs]
  - [如何提供对 AWS Glue 数据目录中资源的跨账户访问权限](https://aws.amazon.com/cn/premiumsupport/knowledge-center/glue-data-catalog-cross-account-access/?nc1=h_ls)
  - [Replication utility for AWS Glue Data Catalog](https://github.com/aws-samples/aws-glue-data-catalog-replication-utility)
  - [Open Source Data Catalog](https://datahubproject.io) ([GitHub](https://github.com/bluishglc/serverless-datalake-example))


### Analysis: EMR
- [AWS EMR Workshop](analytics/emr/101Workshop)
- [aws-emr-best-practices](https://aws.github.io/aws-emr-best-practices/)

- [Develop Code]
  - [EMR Notebooks and SageMaker](https://emr-etl.workshop.aws/emr_notebooks_sagemaker.html)
  Use EMR notebooks to prepare data for machine learning and call SageMaker from the notebook to train and deploy a machine learning model.
  - [Submit EMR Job remotely](analytics/emr/101Workshop/Submit_Job_remotely.md)
  - [如何优雅地提交一个 Amazon EMR Serverless 作业？](https://aws.amazon.com/cn/blogs/china/best-practice-how-to-gracefully-submit-an-amazon-emr-serverless-job/)
  - [如何在 Amazon EMR Serverless 上执行纯 SQL 文件？](https://aws.amazon.com/cn/blogs/china/how-to-execute-plain-sql-files-on-amazon-emr-serverless-solution/)
  - [Spark Optimization and Hands on Workshop](https://catalog.us-east-1.prod.workshops.aws/workshops/481c30f7-8989-40e7-b7fd-f349138ee275/en-US)
  
- [Workflow]
  - [Apache DolphinScheduler 进行数据任务调度](https://aws.amazon.com/cn/blogs/china/data-task-scheduling-using-apache-dolphinscheduler-on-aws/)
  - [AWS 部署无服务器 DolphinScheduler](https://aws.amazon.com/cn/blogs/china/aws-deployment-serverless-dolphinscheduler/)
  - [Using Amazon EMR Serverless, Athena, and Dolphin Scheduler to build an on-cloud and off-cloud data synchronization solution](https://medium.com/@ApacheDolphinScheduler/using-amazon-emr-serverless-athena-and-dolphin-scheduler-to-build-an-on-cloud-and-off-cloud-data-5964031503ee)

- [Install and Delopyment]
  - [How can I permanently install a Spark or Scala-based library on an Amazon EMR cluster](https://aws.amazon.com/premiumsupport/knowledge-center/emr-permanently-install-library/)
  - [EMR_On_Graviton2](analytics/emr/101Workshop/EMR_On_Graviton2.md)
  - [Why use the Glue Catalog v.s other external metastore for Hive](analytics/glue-workshop/Glue-Catalog-FAQ.md) 

- [Performance and HA]
  - [Resolve s3 503 slowdown throttling](https://aws.amazon.com/premiumsupport/knowledge-center/s3-resolve-503-slowdown-throttling/)
  - [Hadoop high availability features of HDFS NameNode and YARN ResourceManager in an Amazon EMR cluster](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-plan-ha-applications.html)
  - [Spark 小文件合并功能在 AWS S3 上的应用与实践](https://aws.amazon.com/cn/blogs/china/application-and-practice-of-spark-small-file-merging-function-on-aws-s3/)
  - [Amazon EMR实战心得浅谈](https://aws.amazon.com/cn/blogs/china/brief-introduction-to-emr-practical-experience/)
  
- [Security]
  - [Introducing Amazon EMR integration with Apache Ranger](https://aws.amazon.com/blogs/big-data/introducing-amazon-emr-integration-with-apache-ranger/)
  - [Enable federated governance using Trino and Apache Ranger on Amazon EMR](https://aws.amazon.com/blogs/big-data/enable-federated-governance-using-trino-and-apache-ranger-on-amazon-emr/)

### Data On EKS
  - [EMR on EKS Best Practice Guide](https://aws.github.io/aws-emr-containers-best-practices/)
  - [EMR on EKS workshop](analytics/emr/emr-on-eks)
  - [Mobileye: Spark on EKS migration](https://aws.amazon.com/cn/blogs/containers/mobileye-revolutionizing-hd-map-creation-for-autonomous-vehicles-with-spark-on-amazon-eks/)
  - [Tool to convert spark-submit to StartJobRun EMR on EKS API](analytics/emr/emr-on-eks/Convert-API-Tools.md)
  - [Orchestrate an Amazon EMR on Amazon EKS Spark job with AWS Step Functions](https://aws.amazon.com/cn/blogs/big-data/orchestrate-an-amazon-emr-on-amazon-eks-spark-job-with-aws-step-functions/)
  - [data-on-eks](https://awslabs.github.io/data-on-eks/)
  - [EMR on EKS 与 Apache Kyuubi 的数据驱动之旅](https://aws.amazon.com/cn/blogs/china/a-data-driven-journey-with-emr-on-eks-and-apache-kyuubi/)
  - [Spark on EKS workshop](https://catalog.us-east-1.prod.workshops.aws/workshops/9ae0382f-c40a-44d4-a604-e1b378866323/en-US)

### Stream - Flink and Spark Streaming
- [Flink on EMR]
  - [可持续性最佳架构实践—基于Spot的Flink作业集群部署与优化](https://aws.amazon.com/cn/blogs/china/flink-on-eks-reuse-recycle/)
  - [Amazon EMR on EKS with Apache Flink: A scalable, reliable, and efficient data processing platform](https://aws.amazon.com/blogs/big-data/introducing-amazon-emr-on-eks-with-apache-flink-a-scalable-reliable-and-efficient-data-processing-platform/)
- [基于 Hudi + Flink多流拼接（大宽表）最佳实践](https://mp.weixin.qq.com/s/Kn-amxHSsyl7gPEdZpkpUw)
- [ClickStream workshop](https://catalog.workshops.aws/clickstream/en-US)
- [Clickstream Analytics on AWS](https://docs.aws.amazon.com/solutions/latest/clickstream-analytics-on-aws/solution-overview.html)
- [多库多表场景下使用Amazon EMR CDC实时入湖](https://aws.amazon.com/cn/blogs/china/best-practice-of-using-amazon-emr-cdc-to-enter-the-lake-in-real-time-in-a-multi-database-multi-table-scenario/)


### Stream - Kinesis
- [How to do analysis and virtulization DynamoDB](analytics/How-to-do-Virtulization-DynamoDB.md)
- [AWS Kinesis Workshop](analytics/kinesis/101Workshop)
- [Sending Data to an Amazon Kinesis Data Firehose Delivery Stream](analytics/kinesis/Write-Kinesis-using-Agent.md)
- [lambda as a consumer for kinesis](https://aws.amazon.com/blogs/compute/using-aws-lambda-as-a-consumer-for-amazon-kinesis)
  
### Stream - Kafka
- [MSK Workshop](analytics/msk/101Workshop/README.md)
- [AWS Streaming Data Solution for Amazon MSK](https://aws.amazon.com/solutions/implementations/aws-streaming-data-solution-for-amazon-msk/)
- [Kafka UI](https://github.com/provectus/kafka-ui)
  
- [Connection]
  - [Secure connectivity patterns to access Amazon MSK across AWS Regions](https://aws.amazon.com/blogs/big-data/secure-connectivity-patterns-to-access-amazon-msk-across-aws-regions/)
  - [exposing kafka public](https://dvirgiln.github.io/exposing-kafka-throw-different-aws-vpcs/)
  - [Connect to Amazon MSK Serverless from your on-premises network](https://aws.amazon.com/blogs/big-data/connect-to-amazon-msk-serverless-from-your-on-premises-network/)
  - [Kafka/MSK Cluster connection issue](https://aws.amazon.com/premiumsupport/knowledge-center/msk-cluster-connection-issues/)
  - [MSK now offers multi-VPC private connectivity and cross-account access](https://aws.amazon.com/blogs/big-data/connect-kafka-client-applications-securely-to-your-amazon-msk-cluster-from-different-vpcs-and-aws-accounts/)

- [MSK Connect](https://aws.amazon.com/blogs/aws/introducing-amazon-msk-connect-stream-data-to-and-from-your-apache-kafka-clusters-using-managed-connectors/)
  - [Run Kafka Connect as Fargate Docker containers and deploy MirrorMaker configuration files](https://github.com/aws-samples/kafka-connect-mm2)
  - [MirrorMaker deployment](https://github.com/apache/kafka/blob/trunk/connect/mirror/README.md)
  - [Create a low-latency source-to-data lake pipeline using Amazon MSK Connect, Apache Flink, and Apache Hudi](https://aws.amazon.com/blogs/big-data/create-a-low-latency-source-to-data-lake-pipeline-using-amazon-msk-connect-apache-flink-and-apache-hudi/)

- [Reliability]
  - [MSK 可靠性最佳实践 msk-reliability-best-practice](https://aws.amazon.com/cn/blogs/china/msk-reliability-best-practice/)

- [Performance & Cost]
  - [The tiered storage for Amazon MSK](https://aws.amazon.com/cn/blogs/big-data/retain-more-for-less-with-tiered-storage-for-amazon-msk/)
  - [Safely remove Kafka brokers from Amazon MSK provisioned clusters](https://aws.amazon.com/blogs/big-data/safely-remove-kafka-brokers-from-amazon-msk-provisioned-clusters/)
  
### Ad-hoc and Interactive query: Athena
- [Automate athena query by lambda and step function](analytics/athena-automate)
  - [Automate run Athena_name_query and prepared_statement](analytics/athena-automate/Athena_name_query_prepared_statement.md)

- [How to use the Athena to create the complex embeded table and query the table](analytics/athena-complex-table/Athena-complex-table-creation.md)

- [Split and search comma separated column in Athena](analytics/athena-complex-table/Split-search-comma-seprated-column.md)

- [Amazon Athena Workshop](analytics/athena-workshop/Athena-workshop.md)
  - [Athena_access_control](analytics/athena-workshop/Athena_access_control.md)

- [Athena Perfomrance]
  - [Top 10 Performance Tuning Tips for Amazon Athena](https://aws.amazon.com/cn/blogs/big-data/top-10-performance-tuning-tips-for-amazon-athena/)
  - [Using athena partition projection or glue partition indexes to improve athena query performance](https://aws.amazon.com/cn/blogs/china/amazon-athena-partition-projection-and-glue-partition-indexes-performance-comparison/)

- [Use CTAS statements with Amazon Athena to reduce cost and improve performance](https://aws.amazon.com/blogs/big-data/using-ctas-statements-with-amazon-athena-to-reduce-cost-and-improve-performance/)

- [Athena adds cost details to query execution plans](https://aws.amazon.com/about-aws/whats-new/2021/11/amazon-athena-cost-details-query-execution-plans/)

- [How to get results from Athena for the past 7 days](analytics/athena-workshop/How_to_query_past_7_days_result.md)

- [China region S3 Tables + Glue + Athena Iceberg demo with Olist e-commerce data](analytics/s3-tables-olist/README.md)

### Data Warehouse: Redshift
- [Usage]
  - [Cross-Account Data Sharing for Amazon Redshift](https://aws.amazon.com/blogs/aws/cross-account-data-sharing-for-amazon-redshift/)
  - [redshift one page](https://github.com/aws/awesome-redshift)
  - [Automate Redshift ETL](analytics/lambda-redshift)
  - [Redshift ML](analytics/redshift-ml/Readme.md)
  - [Create-Redshift-ReadOnly-User](analytics/redshift-ml/Create-ReadOnly-User.md)
  - [Glue Studio supports Redshift Serverless](https://aws.amazon.com/about-aws/whats-new/2023/07/aws-glue-studio-amazon-redshift-serverless/)
  - [Redshift auto mounting Glue Catalog](https://aws.amazon.com/about-aws/whats-new/2023/07/amazon-redshift-automatic-mounting-aws-glue-data-catalog/)
  - [Iceberg table support on Redshift](https://aws.amazon.com/about-aws/whats-new/2023/07/amazon-redshift-querying-apache-iceberg-tables/)
  
- [Redshift performance]
  - [使用 Amazon Glue 来调度 Amazon Redshift 跑 TPC-DS Benchmark](https://aws.amazon.com/cn/blogs/china/use-amazon-glue-to-schedule-amazon-redshift-run-tpc-ds-benchmark/)
  - [Cloud DataWarehouse Benchmark](https://github.com/awslabs/amazon-redshift-utils/tree/master/src/CloudDataWarehouseBenchmark/Cloud-DWB-Derived-from-TPCDS)
  - [Redshift 高并发分析查询最佳实践与解决方案](https://aws.amazon.com/cn/blogs/china/best-practices-and-solutions-for-high-concurrency-analytical-queries-in-the-serverless-architecture/)

- [CDC to Redshift]
  - [CDC from On-Premises SQL Server to Amazon Redshift](https://aws.amazon.com/cn/blogs/apn/change-data-capture-from-on-premises-sql-server-to-amazon-redshift-target/)

- [ClickHouse and S3]
  - [Integrating ClickHouse and S3 Compatible Storage](https://dzone.com/articles/clickhouse-s3-compatible-object-storage)
  - [ClickHouse S3 table function](https://clickhouse.com/docs/en/sql-reference/table-functions/s3/)
  - [ClickHouse Cloud & Amazon S3 Express One Zone: Making a blazing fast analytical database even faster](https://aws.amazon.com/cn/blogs/storage/clickhouse-cloud-amazon-s3-express-one-zone-making-a-blazing-fast-analytical-database-even-faster/)
  - [字节跳动 ByteHouse 云原生之路 – 计算存储分离与性能优化](https://aws.amazon.com/cn/blogs/china/bytehouse-road-to-cloud-native-separation-of-computing-and-storage-and-performance-optimization/)

- [Scheduling SQL queries on your Amazon Redshift](https://aws.amazon.com/blogs/big-data/scheduling-sql-queries-on-your-amazon-redshift-data-warehouse/)

- [Streaming datawarehouse]
  - [Real-time analytics with Amazon Redshift streaming ingestion](https://aws.amazon.com/cn/blogs/big-data/real-time-analytics-with-amazon-redshift-streaming-ingestion/)
  - [Streaming ingestion official doc](https://docs.aws.amazon.com/redshift/latest/dg/materialized-view-streaming-ingestion.html)

### Search and analytics: OpenSearch Service
- [Loading Streaming Data into Amazon Elasticsearch Service](analytics/es-lambda)

- [Amazon Elasticsearch Service Workshop](https://www.aesworkshops.com/)

- [Elasticsearch Service Snapshot Lifecycle](analytics/elasticsearch-lifecycle)
- [Automating Index State Management for Amazon OpenSearch Service](https://aws.amazon.com/blogs/big-data/automating-index-state-management-for-amazon-opensearch-service/)

- [SAML Authentication for Kibana](analytics/saml-kibana)

- [Search DynamoDB Data with Amazon Elasticsearch Service](https://search-ddb.aesworkshops.com/01-intro.html)

- [Log Hub workshop](https://log-hub.docs.solutions.gcr.aws.dev/workshop/introduction/)

- [使用Fluent Bit与Amazon OpenSearch Service构建日志系统](https://aws.amazon.com/cn/blogs/china/build-a-logging-system-with-fluent-bit-and-amazon-opensearch-service/)

- [Simple FAQ Bot](analytics/faq-bot/README.md)

- [OpenSearch cross cluster replication - DR or HA](https://aws.amazon.com/cn/blogs/china/no-subscription-fee-teach-you-how-to-use-cross-cluster-replication-in-amazon-opensearch-service/)
  
### Governance
- [Lake Formation]
  - [Lake Formation Workshop](analytics/lakeformation/lakeformation-workshop.md)
  - [AWS Lake Formation Tag-based access control](https://aws.amazon.com/cn/blogs/big-data/easily-manage-your-data-lake-at-scale-using-tag-based-access-control-in-aws-lake-formation/)
  - [Athena Support Lake Formation fine-grained-access-control](https://aws.amazon.com/cn/about-aws/whats-new/2022/11/amazon-athena-support-lake-formation-fine-grained-access-control/)

- [Data Quality with Deequ]
  - [AWS Lab deequ](https://github.com/awslabs/deequ)
  - [Scala: Test data quality at scale with Deequ](https://aws.amazon.com/blogs/big-data/test-data-quality-at-scale-with-deequ/)
  - [Python: Testing data quality at scale with PyDeequ](https://aws.amazon.com/blogs/big-data/testing-data-quality-at-scale-with-pydeequ/)
  - [Monitor data quality in your data lake using PyDeequ and AWS Glue](https://aws.amazon.com/blogs/big-data/monitor-data-quality-in-your-data-lake-using-pydeequ-and-aws-glue/)
  - [Building a serverless data quality and analysis framework with Deequ and AWS Glue](https://aws.amazon.com/blogs/big-data/building-a-serverless-data-quality-and-analysis-framework-with-deequ-and-aws-glue/)

- [Data Quality with Great Expectations]
  - [Great Expectations Github](https://github.com/great-expectations/great_expectations)
  - [Great Expectations Home page](https://greatexpectations.io/expectations/)
  - [Expectations List](https://greatexpectations.io/expectations)
  - [Provide data reliability in Amazon Redshift at scale using Great Expectations library](https://aws.amazon.com/blogs/big-data/provide-data-reliability-in-amazon-redshift-at-scale-using-great-expectations-library/)
  - [Monitoring Data Quality in a Data Lake Using Great Expectations and Allure-Built Serverless](https://towardsdatascience.com/monitoring-data-quality-in-a-data-lake-using-great-expectations-and-allure-built-serverless-47fa1791af6a)

- [Data Lineage](analytics/governance/Data_Lineage.md)
  - [Data Lakehouse数据血缘分析Agent + MCP + Neptune + open lineage](https://github.com/aws-samples/sample-of-lakehouse-data-lineage-with-aws-strands-agents-and-mcp)

- [Metadata management]
  - [Build a trusted foundation for data and AI using Alation and Amazon SageMaker Unified Studio](https://aws.amazon.com/blogs/big-data/build-a-trusted-foundation-for-data-and-ai-using-alation-and-amazon-sagemaker-unified-studio/) 

### BI
- [Amazon QuickSight Workshop](https://learnquicksight.workshop.aws/en/)
  - [Configure ADFS Identity Federation with Amazon QuickSight](https://aws.amazon.com/blogs/business-intelligence/configure-adfs-identity-federation-with-amazon-quicksight/)
  - [Enabling Amazon QuickSight federation with Azure AD](https://aws.amazon.com/blogs/big-data/enabling-amazon-quicksight-federation-with-azure-ad/)
  - [Manage users and group memberships on Amazon QuickSight using SCIM events generated in IAM Identity Center with Azure AD](https://aws.amazon.com/blogs/business-intelligence/manage-users-and-group-memberships-on-amazon-quicksight-using-scim-events-generated-in-iam-identity-center-with-azure-ad/)
  - [AWS Managed Microsoft AD to authenticate users in QuickSight](https://repost.aws/knowledge-center/quicksight-authenticate-active-directory)
  - [QuickSight deployment models for cross-account and cross-Region access to Redshift and RDS](https://aws.amazon.com/cn/blogs/big-data/amazon-quicksight-deployment-models-for-cross-account-and-cross-region-access-to-amazon-redshift-and-amazon-rds/)

- [Athena integrated with PowerBI Desktop and PowerBI Service](https://docs.aws.amazon.com/athena/latest/ug/connect-with-odbc-and-power-bi.html)

- [Integrate Power BI with Amazon Redshift for insights and analytics](https://aws.amazon.com/blogs/big-data/integrate-power-bi-with-amazon-redshift-for-insights-and-analytics/)

### Open Table Formats - Delta Lake, Hudi, Iceberg
- [DataBricks]
  - [Migrating Transactional Data to a Delta Lake using AWS DMS](https://databricks.com/blog/2019/07/15/migrating-transactional-data-to-a-delta-lake-using-aws-dms.html)
  
  - [Hudi]
    - [How EMR Hudi works](https://docs.aws.amazon.com/emr/latest/ReleaseGuide/emr-hudi-how-it-works.html)

  - [Iceberg]
    - [自建iceberg上的数据迁移至S3 tables里的工具](https://github.com/aws-samples/apache-iceberg-tables-migration-tool/)
- [Delta Lake]
  - [Glue and Hudi](https://mp.weixin.qq.com/s/9z4rmokVJJpc14qosXLU8g)

### Data Agent
- [Volcengine Data Agent](https://docs.volcengine.com/docs/data-agent?lang=zh)
- [Frontier and Center: Why your data agents need a “wind tunnel”](https://cloud.google.com/blog/products/data-analytics/a-data-simulator-to-test-agents)
  
## IOT
### IoT Core
- [IoT-Workshop](iot/IoT-Workshop.md)

- [AWS IoT Events Quick Start](iot/IoT-Events)

- [Ingest data to IoT core and using lambda write date to RDS PostgreSQL](lambda/databases/lambda-write-postgresql/lambda-write-postgreSQL.md)

- [IoT DR solution](https://aws.amazon.com/solutions/implementations/disaster-recovery-for-aws-iot/)

### IoT Timeseries

### OEE
- [AWS IoT SiteWise Workshop](https://iot-sitewise.workshop.aws/)

### IoT analytics
- [AWS IoT Analytics Workshop](https://iot-analytics.workshop.aws/)

- [AWS IoT Analytics Performance](iot/IoT-Analytics/Ingest-IoT-Analytics-PerformanceTest.md)

- [Using AWS IoT and Amazon SageMaker to do IoT Devices Predictive Maintenance](iot/IOT-SageMaker-Predictive-Maintenance/README.md)

- [IoT Time-series Forecasting for Predictive Maintenance](https://github.com/aws-samples/amazon-sagemaker-aws-greengrass-custom-timeseries-forecasting)

### Edge
- [AWS IoT Greengrass V2 Workshop](iot/IoT-Greengrass/Iot-greengrass-v2-workshop.md)
- [Edge Digital Operations Workshop](https://aws-samples.github.io/sample-edge-to-cloud-digital-ops-workshop/)

### OTA
- [Building a Scalable Standardized Pipeline for Automotive OTA on AWS](https://aws.amazon.com/blogs/industries/building-a-scalable-standardized-pipeline-for-automotive-ota-on-aws/)

### AIOT
- [制造业端到端(AIOT)动手训练营](https://www.mfgee.ml/)

## Security
本地笔记按类型整理在 [security](security/README.md)：identity-and-access / data-protection / threat-detection-and-compliance / network-and-app-protection / secure-development。


- [AWS Security Hands on Lab - URL need whitelist](http://security.bwcx.me/)
- [AWS Security Hands on Lab2](https://seclab.cloudguru.run/1.introduction/)
- [Public Access Consideration](security/network-and-app-protection/Public_Access_Consideration.md)
- [Curated list of links, references, books videos, tutorials, Exploit, CTFs, Hacking Practices etc. which are related to AWS Security](https://github.com/jassics/awesome-aws-security)
- [An AWS Pentesting tool that lets you use one-liner commands to backdoor an AWS account's resources](https://endgame.readthedocs.io/en/latest/)
- [Top 2022 AWS data protection service and cryptography tool](https://aws.amazon.com/blogs/security/top-2022-aws-data-protection-service-and-cryptography-tool-launches/)

### Security For AI and AI For Security
  - [AI 时代的网络安全新范式：从边界防御走向持续验证、最小授权与智能体治理](security/ai_security/02_AI_Cybersecurity.pdf) - 金融科技高管研讨会 AI 安全 Session 回顾：AI 让攻防速度不对称，安全工作从定期扫描转向持续验证、最小授权和智能体治理
  - [Cyber recovery on AWS: A reference approach for recovering from ransomware and destructive events](https://aws.amazon.com/blogs/architecture/cyber-resilience-on-aws-a-reference-approach-for-recovery-from-ransomware-and-destructive-events/)
  - [AWS Continuum - Security Agent Workshop](https://workshop-eval.gcr.aws.dev/events/aiforsecurity-workshop-20260918)
    - [Security Agent Workshop 总结](security/secure-development/security-agent/AWS-Security-Agent-实验总结.md)
  - [Break It to Secure It: A Hands-on Agent Governance Workshop](https://catalog.us-east-1.prod.workshops.aws/workshops/bf8d9c7e-b59e-4093-bacd-0a473f5ef137/en-US)
  - [ARTEX - Autonomous penetration testing with Self-hosted multi-agent offensive security](https://github.com/BaaRai/ARTEX)
    - It explores, it doesn't chat. Goal decomposition, intent dispatch, worker execution and write-back form a closed loop that keeps advancing until the goal is proven.
    - Findings with evidence. A recording MITM proxy and a browser extension capture real traffic; findings, evidence quotes and retests are tied to the exact request/response.
    - Autonomy with brakes. Human-in-the-loop approvals, argv-prefix rules, scope/deny gates, token and turn budgets, a target noise governor, and prompt-injection framing on tool output.
  - [CyberStrikeAI - Closed](https://github.com/aipentest/cyberstrikeai)
    - [cyberstrike](https://cyberstrike.io/zh/)
  - [Security Radar](https://github.com/aws-samples/sample-security-radar)
    - The trigger for AWS Security Agent and AWS Continuum: a security headline from the outside world → the exact line in your code → a validated patch delivered as a pull / merge request — and, until that patch ships, a virtual patch at the edge with AWS WAF and Route 53 Resolver DNS Firewall.
### Encryption
#### KMS
  - [Share-CMK-across-multiple-AWS-accounts](security/data-protection/kms/Share-CMK-across-multiple-AWS-accounts.md)
  - [Using-SM-Key-Algorithm-in-China](security/data-protection/kms/Using-SM-Key-Algorithm-in-China.md)
  - [Demystifying KMS keys operations, bring your own key (BYOK), custom key store, and ciphertext portability](https://aws.amazon.com/blogs/security/demystifying-kms-keys-operations-bring-your-own-key-byok-custom-key-store-and-ciphertext-portability/)
  - [bring your own key to AWS KMS](https://aws.amazon.com/blogs/security/how-to-byok-bring-your-own-key-to-aws-kms-for-less-than-15-00-a-year-using-aws-cloudhsm/)
  - [Multi-Region keys in AWS KMS](https://docs.aws.amazon.com/kms/latest/developerguide/multi-region-keys-overview.html)
#### Cryptography
  - [post-quantum cryptography - PQC]
    - [AWS post-quantum cryptography migration plan](https://aws.amazon.com/blogs/security/aws-post-quantum-cryptography-migration-plan/)
    - [后量子密码（PQC）研究：监管时间表、AWS 服务就绪状态与行业共识](security/ai_security/PQC-research.md) - 汇总 AWS 迁移指南、AWS PQ 就绪页（约 100 项服务：70 项控制面透明升级、多项需 opt-in、Classic LB 无计划）、NIST IR 8547 终版（2030 弃用 / 2035 禁用）与九家公司联合声明，含迁移步骤、AWS 客户检查清单和 AI 场景的关系
    - [交易所后量子密码迁移应对：一页简报](security/ai_security/后量子密码PQC%20-%20交易所后量子密码迁移应对-一页简报.html)
    - [交易所钱包签名后量子风险与加固：一页图](security/ai_security/后量子密码PQC%20-%20交易所钱包签名后量子风险与加固-一页图.html)

### Credential - Secret Manager
- [Secret Manager quick start demo](security/data-protection/secret-mgr/README.md)

- [Cross-Accounts-Secrets](security/data-protection/secret-mgr/Cross-Accounts-Secrets.md)
### Certificate - Certificate Manager
- [Upload-SSL-Certificate](security/data-protection/acm/Upload-SSL-Certificate.md)

- [Create certificate using openssl](security/data-protection/acm/create-certificate-openssl.md)

- [Free SSL certificate](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/SSL-on-amazon-linux-2.html#letsencrypt)

- [3rd party PCA](https://docs.cloudera.com/cdp-private-cloud-base/7.1.6/security-encrypting-data-in-transit/topics/cm-security-use-case-1.html)
- [How to build a CA hierarchy across multiple AWS accounts and Regions for global organization](https://aws.amazon.com/blogs/security/how-to-build-a-ca-hierarchy-across-multiple-aws-accounts-and-regions-for-global-organization/)

- [Validate the ACM certificate]
  - [Switch acm certificate validation](https://aws.amazon.com/cn/premiumsupport/knowledge-center/switch-acm-certificate/)
  - [Troubleshooting acm certificate email validation](https://aws.amazon.com/premiumsupport/knowledge-center/acm-email-validation-custom/?nc1=h_ls)

### Asset Management and Compliance
- [How to use the RDK for AWS Config Automation](security/threat-detection-and-compliance/aws-config/GetStartConfigRDS.md)
- [select * from cloud](https://steampipe.io/)
- [BMW automation compliance-at-scale](https://aws.amazon.com/blogs/mt/how-bmw-group-uses-automation-to-achieve-end-to-end-compliance-at-scale-on-aws/)

### AuthN and AuthZ
- [Connect to Your Existing AD Infrastructure](security/identity-and-access/Connect-to-Existing-AD-Infrastructure.md)

- [Cognito User Pool alternative solution - Authing demo](https://github.com/aws-samples/aws-authing-demo)
- [Cognito with WeChat integration](https://aws.amazon.com/cn/blogs/china/amazon-cognito-wechat-deployment-1/)
- [integrate Amazon SES with an Amazon Cognito user pool](https://repost.aws/knowledge-center/cognito-user-pool-ses-integration)
  
- [Summary the Single-Sign-On cases](security/identity-and-access/sso/SSO-OnePage.md)
  - [Enabling Federation to AWS console using Windows Active Directory, ADFS, and SAML 2.0](security/identity-and-access/sso/Using-ADFS-SSO.md)
  - [Using IAM federation and Switch role to implement the Single Sign On multiple AWS Accounts](https://amazonaws-china.com/cn/blogs/china/enable-single-sign-on-sso-and-aws-multi-account-management-for-enterprise-users-with-aws-federation-authentication/)
  - [Okta-OpenID-AWS-in-the-Browser](security/identity-and-access/sso/Okta-OpenID-AWS-in-the-Browser.md)
  - [Enabling custom identity broker access to the AWS console](security/identity-and-access/sso/Customer_Idp_Broker_access_aws_console.md)
  - [Grant my Active Directory users access to the API or AWS CLI with AD FS](https://aws.amazon.com/premiumsupport/knowledge-center/adfs-grant-ad-access-api-cli/)
  - [Using-temporary-credentials-with-AWS-resources](security/identity-and-access/Using-temporary-credentials-with-AWS-resources.md)
  - [Okta - AWS China multi-account console integration](security/identity-and-access/sso/Okta-multiple-accounts-integration.md)
  - [Keycloak on aws](https://github.com/aws-samples/keycloak-on-aws)
  - [Keycloak with Okta OpenID Connect Provider](https://ultimatesecurity.pro/post/okta-oidc/)
  - [Managing temporary elevated access just-in-time access to your AWS environment](https://aws.amazon.com/cn/blogs/security/managing-temporary-elevated-access-to-your-aws-environment/)
  - [Using global region SSO service to federate China region console](https://aws.amazon.com/cn/blogs/china/use-amazon-cloud-technology-single-sign-on-service-for-amazon-cloud-technology-china/)

- [Automatically rotate IAM user access keys at scale](https://docs.aws.amazon.com/prescriptive-guidance/latest/patterns/automatically-rotate-iam-user-access-keys-at-scale-with-aws-organizations-and-aws-secrets-manager.html)

- [Access Role outside AWS]  
  - [利用IAM Roles Anywhere 授权云外设备访问AWS资源](https://aws.amazon.com/cn/blogs/china/use-amazon-cloud-technology-iam-roles-anywhere-to-authorize-off-cloud-devices-to-access-aws-resources/)
  - [Extend AWS IAM roles to workloads outside of AWS with IAM Roles Anywhere](https://aws.amazon.com/blogs/security/extend-aws-iam-roles-to-workloads-outside-of-aws-with-iam-roles-anywhere/)
- [site-auth：给 CloudFront 站点加 Cognito 登录（Lambda@Edge）](security/identity-and-access/site-auth/README.md)
- [Reduce risks of user sign-up fraud and SMS pumping with Amazon Cognito user pools](https://aws.amazon.com/blogs/security/reduce-risks-of-user-sign-up-fraud-and-sms-pumping-with-amazon-cognito-user-pools/)
  
### Sensitive Data
- [How to bootstrap sensitive data in EC2 User Data](security/data-protection/How-to-bootstrap-sensitive-data-in-EC2-userdata.md)

### Threat detection - GuardDuty
- [GuardDuty Simulator](security/threat-detection-and-compliance/guard-duty/README.md)

### WAF
- [aws-deployment-with-fortiweb-waf](https://www.amazonaws.cn/en/solutions/waf-using-fortiweb/?nc2=h_ql_sol_for) [Source Code](https://github.com/aws-samples/aws-deployment-with-fortiweb-waf)
- [WAF Agent Bot](https://github.com/aws-samples/sample-building-a-conversational-ai-agent-for-aws-waf-analysis-with-agentcore)
- [AWS WAF-Workshop](security/network-and-app-protection/waf/WAF-Workshop.md)
- [WAF-Simulation-With-DVWA](security/network-and-app-protection/waf/WAF-Simulation-With-DVWA.md)
- [使用 Amazon WAF 进行 Captcha人机验证](https://aws.amazon.com/cn/blogs/china/use-amazon-waf-for-captcha-man-machine-verification/)
- [WAF的托管规则说明](security/network-and-app-protection/waf/WAF的托管规则说明.md)
- [中国区抗DDoS方案](https://www.nwcdcloud.cn/articledetail.aspx?id=63)
- [Strengthen Your Web Application Defenses with AWS WAF](https://catalog.us-east-1.prod.workshops.aws/workshops/81e94a4b-b47f-4acc-a284-914c4514d50f/zh-CN)
- [AWS WAF AntiDDoS - Global Region](https://aws.amazon.com/cn/blogs/china/new-aws-waf-antiddos-managed-rules/)
- [AWS WAF Rules Reviewer: 一键审查你的 WAF 配置](https://github.com/chenghit/aws-waf-rules-reviewer)

### Permission - IAM Policy, S3 Policy, RAM Policy
- [Policy evaluation logic](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html)

- [How can I use permissions boundaries to limit the scope of IAM users and roles and prevent privilege escalation?](https://aws.amazon.com/premiumsupport/knowledge-center/iam-permission-boundaries/?nc1=h_ls)

- [Enforce MFA authentication for IAM users](https://aws.amazon.com/premiumsupport/knowledge-center/mfa-iam-user-aws-cli/)

- [How can I use IAM roles to restrict API calls from specific IP addresses](https://aws.amazon.com/premiumsupport/knowledge-center/iam-restrict-calls-ip-addresses/)
- [通过 STS Session Tags 来对 AWS 资源进行更灵活的权限控制 - 但是需要一个认证机制去确保userid可信的](https://aws.amazon.com/cn/blogs/china/use-sts-session-tags-to-perform-more-flexible-permission-control-on-aws-resources/)

### Multi accounts structure
- [Accessing and administering the member accounts in your organization](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_accounts_access.html)
- [Moving an memeber accounts to another organization-Part1](https://aws.amazon.com/cn/blogs/mt/aws-organizations-moving-an-organization-member-account-to-another-organization-part-1/)
- [Moving an memeber accounts to another organization-Part2](https://aws.amazon.com/cn/blogs/mt/aws-organizations-moving-an-organization-member-account-to-another-organization-part-2/)
- [Moving an memeber accounts to another organization-Part13](https://aws.amazon.com/cn/blogs/mt/aws-organizations-moving-an-organization-member-account-to-another-organization-part-3/)

- [Share a subnet with other account](https://aws.amazon.com/premiumsupport/knowledge-center/vpc-share-subnet-with-another-account/)

### SIEM and SOC
- [Security Hub quick start](security/threat-detection-and-compliance/security-hub/securityhub_customer_findings.md)
- [Customer security findings for security hub](security/threat-detection-and-compliance/security-hub/securityhub_customer_findings.md)
- [SIEM on Amazon OpenSearch Service](https://github.com/aws-samples/siem-on-amazon-opensearch-service)
- [Automated Security Response on AWS](https://aws.amazon.com/solutions/implementations/automated-security-response-on-aws/)

### Vulnerability Assessment - Inspector and Alternative
- [PHP2Shell 事件（CVE-2026-109618 / 109619，预认证 RCE）应对要点](security/ai_security/PHP2Shell.pptx) - 业务风险、是否受影响、补丁与临时措施，以及用 Amazon Inspector 发现受影响资产、AWS WAF 规则拦截
- [Inspector alternantive in China region - tenable nessus](https://zh-cn.tenable.com/products/nessus)

## Network
- [Growing AWS internet peering with 400 GbE](https://aws.amazon.com/blogs/networking-and-content-delivery/growing-aws-internet-peering-with-400-gbe/)
### Test Performance/Latency
- [测region之间延迟](https://www.cloudping.co/grid)
- [测当前环境到各region的延迟](https://www.cloudping.info/)
- [测全球主要城市到指定ip的延迟](https://tools.ipip.net/traceroute.php)
- [Check the ip](https://checkip.amazonaws.com/)
- [打造全球网络质量测试和监测系统 - CloudPerf](https://github.com/tansoft/cloudperf)
  
### VPC
本地笔记按类型整理在 [vpc](vpc/README.md)：private-access / connectivity / observability。

- [How to solve private ip exhaustion with private nat solution](https://aws.amazon.com/cn/blogs/networking-and-content-delivery/how-to-solve-private-ip-exhaustion-with-private-nat-solution/)
- [How do I troubleshoot network performance issues between EC2 and on-premises host over the internet gateway](https://aws.amazon.com/premiumsupport/knowledge-center/network-issue-vpc-onprem-ig/)
- [How do I modify the IPv4 CIDR block of my Amazon VPC](https://aws.amazon.com/premiumsupport/knowledge-center/vpc-ip-address-range/)
  - [How can I modify the CIDR block on my VPC to accommodate more hosts](https://aws.amazon.com/premiumsupport/knowledge-center/vpc-modify-cidr-more-hosts/)

### Keep private - VPC Endpoint and PrivateLink
- [How to verify EC2 access S3 via VPC S3 Endpoint?](vpc/private-access/Access-S3-via-VPC-endpoint.md)

- [Why can’t I connect to an S3 bucket using a gateway VPC endpoint?](https://amazonaws-china.com/premiumsupport/knowledge-center/connect-s3-vpc-endpoint/)

- [The customer have a private subnet without NAT and want to use ssm vpc endpoint to connected to SSM service](vpc/private-access/SSM-VPC-Endpoint-In-China-Region.md)

- [Using VPC PrivateLink to do cross VPC traffic](EC2/networking/ALB-NLB-Route-Traffic-to-Peering-VPC.md)

- [Cross region VPC endpoint access](https://docs.aws.amazon.com/whitepapers/latest/building-scalable-secure-multi-vpc-network-infrastructure/centralized-access-to-vpc-private-endpoints.html#cross-region-endpoint-access)
- [How do I configure cross-Region Amazon VPC interface endpoints to access AWS PrivateLink resources?](https://repost.aws/knowledge-center/vpc-endpoints-cross-region-aws-services)

### NAT and proxy
- [How I can setup transparent proxy - squid](network/squid/Squid-proxy.md)

- [Nginx S3 Reverse Proxy](network/Nginx/Nginx-S3-Reverse-Proxy.md)

### Load balancers
- [NLB-TLS-Termination + Access log](network/nlb/NLB-TLS-Termination.md)

- [Current limits of AWS network load balancers](https://ably.com/blog/limits-aws-network-load-balancers)

- [ALB and NLB Route Traffic to Peering VPC](EC2/networking/ALB-NLB-Route-Traffic-to-Peering-VPC.md)
- [Domain and Host based routing for ALB](https://aws.amazon.com/blogs/aws/new-host-based-routing-support-for-aws-application-load-balancers/)
- [ALB Redirect Domain](EC2/networking/ALB_Redirect_Domain.md)
- [Hostname-as-Target for Network Load Balancers](https://aws.amazon.com/blogs/networking-and-content-delivery/hostname-as-target-for-network-load-balancers/)
- [alb troubleshoot 502 errors](https://aws.amazon.com/premiumsupport/knowledge-center/elb-alb-troubleshoot-502-errors/)
- [Redirect HTTP requests to HTTPS using an Application Load Balancer](https://aws.amazon.com/premiumsupport/knowledge-center/elb-redirect-http-to-https-using-alb/)

### Cross data center and cloud Leasing Line - Direct Connect and VPN
- [Direct Connect Monitoring](network/direct-connect/DX-Monitoring.md)
  - [DX_Ping_check](network/direct-connect/DX_Ping_check.md)
  - [How can I get notifications for Direct Connect scheduled maintenance or events?](https://repost.aws/knowledge-center/get-direct-connect-notifications)

- [DX-Resillency](network/direct-connect/DX-Resillency.md)
  - [How to achieve active-active/active-passive Direct Connect connection](network/direct-connect/How-to-do-DX-Loadbalance.md)
  
- [Amazon Direct Connect inter-region routing for public access resources](https://www.amazonaws.cn/en/new/2021/amazon-direct-connect-inter-region-routing-amazon-web-services-china-regions/)

- [Connect alibaba cloud to aws via vpn](https://www.alibabacloud.com/blog/connect-alibaba-cloud-to-aws-via-vpn-gateway_593915)

- [AWS Direct Connect SiteLink: send data from one Direct Connect location to another, bypassing AWS Regions](https://aws.amazon.com/blogs/networking-and-content-delivery/introducing-aws-direct-connect-sitelink/)

- [AWS Site-to-Site VPN Private IP VPNs](https://aws.amazon.com/blogs/networking-and-content-delivery/introducing-aws-site-to-site-vpn-private-ip-vpns/)
- [build IPsec tunnels with static or dynamic customer gateway IP addresses - certificate-based VPN](https://repost.aws/knowledge-center/vpn-certificate-based-site-to-site)

- [Direct Connect and AWS Local Zones interoperability patterns](https://aws.amazon.com/blogs/networking-and-content-delivery/aws-direct-connect-and-aws-local-zones-interoperability-patterns/)

- [基于Direct Connect和Transit Gateway实现全球视频会议双中心组网方案](https://aws.amazon.com/cn/blogs/china/based-on-direct-connect-transit-gateway-implement/)

### Cross border transfer
- [Cross region EC2 to EC2 transfering speed testing](network/Cross-region-EC2-connection-benchmark.md)
- [cross-border-data-synchronization with data transfer hub](https://aws.amazon.com/cn/blogs/china/best-practices-for-cross-border-data-synchronization-in-dth/)

### Cross accounts and Cross VPCs - TGW
- [TGW cross account sharing and inter-connection testing](network/tgw-workshop)

- [VPC-Cross-Account-Connection](vpc/connectivity/VPC-Cross-Account-Connection.md)

- [VPC Lattice](vpc/connectivity/VPC_Lattice.md) - 应用层服务网络：跨 VPC、跨账号用服务名互相调用，IAM 鉴权，不依赖 Peering / TGW，CIDR 重叠也可用；与 Peering、TGW、PrivateLink、ALB、服务网格的区别；以及 AgentCore Gateway 为什么要用它连接 VPC 里的私有 MCP Server 和 API（resource gateway，托管与自管两种模式）

- [Building a Solution for China Cross-Border VPC Connection](https://aws.amazon.com/cn/blogs/apn/building-a-solution-for-china-cross-border-vpc-connection/)

### Acceleration network
- [Using Amazon Global Accelerator to improve cross board request improvement](network/aga/README.md)
- [Measuring AWS Global Accelerator performance and analyzing results](https://aws.amazon.com/blogs/networking-and-content-delivery/measuring-aws-global-accelerator-performance-and-analyzing-results/)

- [Amazon CloudFront Extensions](https://awslabs.github.io/aws-cloudfront-extensions/)

- [Enable the HTTPS access for CloudFront](network/edge/CloudFront_HTTPS_Access.md)
  - [create-ssl-with-cloudfront - China CloudFront SSL Plugin](https://www.amazonaws.cn/en/getting-started/tutorials/create-ssl-with-cloudfront/)
  - [External Server Authorization with Lambda@Edge](https://aws.amazon.com/blogs/networking-and-content-delivery/external-server-authorization-with-lambdaedge/)

- [Optimizing performance for users in China with Amazon Route 53 and Amazon CloudFront](https://aws.amazon.com/blogs/networking-and-content-delivery/optimizing-performance-for-users-in-china-with-amazon-route-53-and-amazon-cloudfront/)

- [使用 Amazon CloudFront + Amazon S3 + AWS Lambda@Edge 动态调用业务接口生成图片](https://aws.amazon.com/cn/blogs/china/use-amazon-cloudfront-amazon-s3-aws-lambda-edge-to-dynamically-call-business-interfaces-to-generate-images/)

- [Using CloudFront Origin Shield to protect your origin in a multi-CDN deployment](https://aws.amazon.com/cn/blogs/networking-and-content-delivery/using-cloudfront-origin-shield-to-protect-your-origin-in-a-multi-cdn-deployment/)
- [Protecting workloads on AWS from the Instance to the Edge](https://protecting-workloads.awssecworkshops.com/workshop/)
- [CloudFront support HTTP/3](https://aws.amazon.com/blogs/aws/new-http-3-support-for-amazon-cloudfront/)
  
### Network Security
- [GWLB Example](network/GWLB/GWLB_Example.md)

- [Transit Gateway Connect 集成FortiGate安全服务](network/tgw-workshop/TGW-Connect.md)

- [How to check the Internet Traffic with VPC Flow?](vpc/observability/VPC-Flowlogs-Analysis.md)

- [Traffic Mirror]
  - [Using VPC Traffic Mirroring to monitor and secure your VPC](https://aws.amazon.com/cn/blogs/networking-and-content-delivery/using-vpc-traffic-mirroring-to-monitor-and-secure-your-aws-infrastructure/)
  - [借助 VPC Traffic Mirroring 构建网络入侵检测系统](https://aws.amazon.com/cn/blogs/china/using-vpc-traffic-mirroring-to-construct-network-intrusion-detection-system-update/)
  - [VPC traffic mirror 集成FortiGate安全分析](https://aws.amazon.com/cn/blogs/china/aws-traffic-mirroring-service-integration-fortigate-security-analysis/)
  - [使用 GWLB 和 FortiGate 作为流量镜像的替代方案](https://aws.amazon.com/cn/blogs/china/using-gwlb-and-fortigate-as-an-alternative-to-traffic-mirroring/)

### DNS
#### Route 53
本地笔记按类型整理在 [R53](R53/README.md)：hosted-zone-records / faq / resolver-multi-account。

- [Route53 in China region](R53/README.md)

- [How do I troubleshoot Route53 geolocation routing issues](https://aws.amazon.com/premiumsupport/knowledge-center/troubleshoot-route53-geolocation/)

- [Route53 Routing Policy](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy.html)

- [Route53 Resolver](R53/resolver-multi-account/R53-Resolver.md)

- [Route53 cross-account-dns](R53/resolver-multi-account/cross-account-dns.md)

#### HTTPDNS
[DNS hijacked using http dns bypass](https://zhuanlan.zhihu.com/p/380524458?utm_medium=social&utm_oi=713845518471532544&utm_psn=1604820811101130752&utm_source=wechat_session)


## Serverless
### Serverless Workshop
- [AWS Serverless Day](https://serverlessday.cbuilder.tech/index.html)

- [Serverless Patterns Collection](https://serverlessland.com/patterns)
- [Serverless code repo Collection](https://serverlessland.com/repos)

- [Serverless coffee workshop](https://workshop.serverlesscoffee.com/0-introduction.html)

- [AWS Serverless SaaS Workshop](https://catalog.us-east-1.prod.workshops.aws/workshops/b0c6ad36-0a4b-45d8-856b-8a64f0ac76bb/en-US)

- [Lambda 10 Years](https://www.allthingsdistributed.com/2024/11/aws-lambda-turns-10-a-rare-look-at-the-doc-that-started-it.html)
- [AWS Serverless Workshop](https://github.com/aws-samples/aws-serverless-workshop-greater-china-region)

### Function as Service - Lambda
本地笔记按类型整理在 [lambda](lambda/README.md)：packaging-deployment / runtimes-web / databases / event-sources / service-integration。

- Lambda integration
  - [Using AWS Lambda with Amazon Kinesis](lambda/event-sources/kinesis-lambda)
  - [How to put the S3 event to Kafka using lambda](analytics/msk/kafka-s3-event-processor.py)
  - [Demo how to send the Lambda logs to S3 and ElasticSearch by using Kiensis Firehose](https://github.com/jw1i/logs-api-firehose-layer.git)
  - [Run the serverless wordpress with AWS Lambda and AWS EFS](https://github.com/aws-samples/cdk-serverless-wordpress)
  - [AWS 告警通知到微信](https://mp.weixin.qq.com/s/HGT6u83ChKGT0B0OtGjnfg)
  - [Lambda write PostgreSQL](lambda/databases/lambda-write-postgreSQL.md)
  - Lambda sent email
    - [Using Amazon SES](lambda/service-integration/scripts/lambda_ses.py)
    - [Using SendCloud](lambda/service-integration/scripts/lambda_ses_sendcloud.py)
    - [利用 Lambda 调用 smtp](https://gist.github.com/rambabusaravanan/dfa2b80369c89ce7517855f4094367e6)
  - [使用 Lambda 函数URL + CloudFront 实现S3镜像回源](https://mp.weixin.qq.com/s/mzRuFciCJXOfQpN-WV9IyA)

- Lambda usage
  - [Schedule-Invoke-Lambda](lambda/event-sources/Schedule-Invoke-Lambda.md)
  - [AWS Lambda Custom Runtime for PHP](lambda/runtimes-web/lambda4php/README.md)
  - [How to clean up the elastic network interface created by Lambda in VPC mode](https://aws.amazon.com/premiumsupport/knowledge-center/lambda-eni-find-delete/?nc1=h_ls)
  - [How to get the lambda public IP address](lambda/service-integration/scripts/lambda-access-internet.py)
  - [How to retrieve the System Manager Parameter Store from lambda](lambda/service-integration/scripts/lambda-ssm-variables.py)
  - [Understanding the Different Ways to Invoke Lambda Functions](https://aws.amazon.com/blogs/architecture/understanding-the-different-ways-to-invoke-lambda-functions/)
  - [Run web applications on AWS Lambda without changing code](https://github.com/aws-samples/aws-lambda-adapter)
  - [Disney use the open source and serverless](https://aws.amazon.com/cn/blogs/opensource/improving-developer-productivity-at-disney-with-serverless-and-open-source/)
  - [Liftshift web app to serverless - part1](https://aws.amazon.com/blogs/compute/lifting-and-shifting-a-web-application-to-aws-serverless-part-1/)
  - [Liftshift web app to serverless - part2](https://aws.amazon.com/blogs/compute/lifting-and-shifting-a-web-application-to-aws-serverless-part-2/)
  - [lambda extensions](https://github.com/aws-samples/aws-lambda-extensions)
  - [利用无服务器技术快速构建全球分布式应用 - 将 Lambda URL 作为 CloudFront 的回源地址, 使用 Route 53 和 CloudFront 就近回源请求](https://aws.amazon.com/cn/blogs/china/use-serverless-technology-to-quickly-build-globally-distributed-applications/)

- Lambda cost
  - [使用 Graviton 2优化Serverless车联网架构](https://aws.amazon.com/cn/blogs/china/optimizing-the-architecture-of-serverless-internet-of-vehicles-with-graviton-2/)
  - [Optimizing your AWS Lambda costs – Part 1](https://aws.amazon.com/blogs/compute/optimizing-your-aws-lambda-costs-part-1/)
  - [Optimizing your AWS Lambda costs – Part 2](https://aws.amazon.com/cn/blogs/compute/optimizing-your-aws-lambda-costs-part-2/)

- Lambda performance
  - [Understanding AWS Lambda scaling and throughput](https://aws.amazon.com/cn/blogs/compute/understanding-aws-lambda-scaling-and-throughput/)
  - [Lambda provisioned capacity autoscaling的实践](https://github.com/awslabs/aws-lambda-web-adapter/blob/main/examples/springboot/template.yaml)
  - [Simplifying serverless best practices with Lambda Powertools](https://aws.amazon.com/cn/blogs/opensource/simplifying-serverless-best-practices-with-lambda-powertools/)
  - [The invisible engineering behind Lambda’s network](https://atoz.amazon.work/feed/content/693139b8-ba8c-4c71-9585-006317feca69)

- [lambda Web adapter](https://github.com/awslabs/aws-lambda-web-adapter)
  - [Using response streaming with AWS Lambda Web Adapter to optimize performance](https://aws.amazon.com/blogs/compute/using-response-streaming-with-aws-lambda-web-adapter-to-optimize-performance/)
- [AWS Lambda – Container Image Support](lambda/packaging-deployment/Lambda-container-image-support.md)
  
### API Gateway
- [Build Private API with API Gateway and integrate with VPC resource via API Gateway private integration](devops/apigw/APIGW-PrivateAPI-PrivateIntegration.md)

- [API Gateway for API design patterns](https://aws.amazon.com/cn/blogs/compute/architecting-multiple-microservices-behind-a-single-domain-with-amazon-api-gateway/)

- [Understanding VPC links in Amazon API Gateway private integrations](https://aws.amazon.com/blogs/compute/understanding-vpc-links-in-amazon-api-gateway-private-integrations/)

- [API Gateway private customer domain](https://github.com/aws-samples/serverless-samples/blob/main/apigw-private-custom-domain-name/README.md)

- [API Gateway Security Workshop](https://catalog.workshops.aws/apigw-security/en-US)
- [使用 AWS Lambda 和 API Gateway 实现微信小程序后端服务](https://aws.amazon.com/cn/blogs/china/use-aws-lambda-and-api-gateway-to-implement-wechat-mini-program-backend-services/)

### Step function
- [Configure Step Functions state machine as a target of Event](integration/EventBridge/Event-Trigger-StepFunction.md)

### Build the serverless - SAM, Chalice, Serverless framework, CDK
- [hello-cdk](https://github.com/liangruibupt/hello-cdk)

- [Build and deploy a serverless application with the SAM CLI in China reigon](https://github.com/liangruibupt/hell-world-sam)

- [SAM templates and lightweight web frameworks](https://53ningen.com/sam-web-fw/)


- [Chalice - A framework for writing serverless applications](https://aws.github.io/chalice/)

### Serverless with AI/ML
- [Create the pandas layer for lambda ](lambda/packaging-deployment/create-pandas-layer-4-lambda.md)


- [Lambda invoke AWS Rekgonition](lambda/service-integration/scripts/call-rekgonition.py)

- [Lambda OpenCV](https://github.com/awslabs/lambda-opencv)


## Migration

### Active Directory
- [How to migrate your on-premises domain to AWS Managed AD?](security/identity-and-access/Migrate_on-premises_domain_to_AWS_Managed_AD.md)

### Database
- [aws-database-migration-samples](https://github.com/aws-samples/aws-database-migration-samples)
  
- [How to migrate MySQL to Amazon Aurora by Physical backup](database/rds/mysql/MySQL_Migrate_Aurora.md)

- [Migrating SQL Server to Amazon RDS using native backup and restore](database/rds/sqlserver/Migrating-SQL-Server-to-Amazon-RDS-using-native-backup-and-restore.md)
  - [Microsoft SQL Server to Amazon S3](https://dms-immersionday.workshop.aws/en/sqlserver-s3.html)
  - [适用于Babelfish为目标的SQL Server数据迁移方法](https://aws.amazon.com/cn/blogs/china/all-colors-are-always-spring-sql-server-data-migration-method-for-babelfish/)

- [Best practices for migrating PostgreSQL databases to Amazon RDS and Amazon Aurora](https://aws.amazon.com/blogs/database/best-practices-for-migrating-postgresql-databases-to-amazon-rds-and-amazon-aurora/)
  - [Migrating data to Amazon Aurora with PostgreSQL](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/AuroraPostgreSQL.Migrating.html)
  

### Data migration tool - DMS
- [DMS Workshop](https://dms-immersionday.workshop.aws/en/intro.html)
- [AWS Database Migration Workshop scenario based](https://catalog.us-east-1.prod.workshops.aws/workshops/77bdff4f-2d9e-4d68-99ba-248ea95b3aca/en-US/)

### Data migration tool - 3rd party tool
- [Migration-Data-From-AliCloud](migration/DataMigration/Migration-Data-From-AliCloud.md)
- [XData](migration/DataMigration/XData.md)
- [Flink CDC Database Data](https://segmentfault.com/a/1190000041009658/en)
- [使用 RisingWave 实现 MSK，Kinesis，RDS MySQL 实时数据同步](https://aws.amazon.com/cn/blogs/china/real-time-data-synchronization-of-msk-kinesis-rds-and-mysql-using-risingwave/)

### Cross Cloud Migration
- [Migrate from AliCoud workshop](http://gotoaws.cloudguru.run/)
- [Assess secure Windows Servers for TCO analysis using Migration Evaluator](https://aws.amazon.com/blogs/mt/assess-secure-windows-servers-for-tco-analysis-using-migration-evaluator/)
- [Resource Discovery for Azure](https://github.com/awslabs/resource-discovery-for-azure)
- [AWS AI-Powered Migration Assistant - Cloud Migration assessment](https://prod.migration.gcr.aws.dev/home)
- [Multicloud Placement Advisor](https://github.com/awslabs/multicloud-placement-advisor)

### File migration
- [Getting Start Transfer Family](migration/TransferFamily/GettingStartTransferFamily.md)

- [Transfer Family to access EFS](https://aws.amazon.com/blogs/aws/new-aws-transfer-family-support-for-amazon-elastic-file-system/)

- [SFTP on AWS](network/SFTPOnAWS.md)
- [What type of endpoint is appropriate for my Transfer Family server](https://repost.aws/knowledge-center/aws-sftp-endpoint-type)
- [基于AWS DataSync 迁移 NetApp NAS上云](https://aws.amazon.com/cn/blogs/china/migrating-netapp-nas-to-cloud-based-on-aws-datasync/)

### VMware migration
[Accelerating Migration Evaluator discovery for VMware environment](https://aws.amazon.com/cn/blogs/migration-and-modernization/accelerating-migration-evaluator-discovery-for-vmware-environment/)

## Modernization
### Database Modernization
  - [RDS to DynamoDB migration assistant agent](https://github.com/aws-samples/sample-ai-assisted-rds-to-dynamodb-migration)
### Code Transformation
  - [Accelerating .NET and SQL Server Modernization using AWS Transform](https://catalog.workshops.aws/atx-sql-server-mod)
    - [AWS Transform Workshop execution record](modernization/aws-transform)
  - [Anthropic Claude: Migrating our Messages API to Rust](https://www.anthropic.com/research/migrating-api-to-rust)
    - 把生产 API 本身当作验证器：在线影子比对时只运行一次模型，再把模型输出回放给 Rust 版本，并在不读取用户内容的前提下，用检查点和差异“指纹”定位、归类不一致之处，交由智能体在内循环（沙箱快速复现）、外循环（影子流量验证）和记忆循环（规则、测试、lint）中修复

### Journey to Adopt Cloud-Native Architecture
- [#1 – Preparing your Applications for Hypergrowth](https://aws.amazon.com/blogs/architecture/journey-to-adopt-cloud-native-architecture-series-1-preparing-your-applications-for-hypergrowth/)
- [#2 – Maximizing System Throughput](https://aws.amazon.com/blogs/architecture/journey-to-adopt-cloud-native-architecture-series-2-maximizing-system-throughput/)
- [#3 – Improved Resilience and Standardized Observability](https://aws.amazon.com/blogs/architecture/journey-to-adopt-cloud-native-architecture-series-3-improved-resilience-and-standardized-observability/)
- [#4 – Governing Security at Scale and IAM Baselining](https://aws.amazon.com/blogs/architecture/journey-to-adopt-cloud-native-architecture-series-4-governing-security-at-scale-and-iam-baselining/)
- [#5 – Enhancing Threat Detection, Data Protection, and Incident Response](https://aws.amazon.com/blogs/architecture/journey-to-adopt-cloud-native-architecture-series-5-enhancing-threat-detection-data-protection-and-incident-response/)
## Storage

S3 本地笔记按类型整理在 [storage/S3](storage/S3/README.md)：data-transfer / security / storage-management / object-access。

### S3 cross region or cross cloud OSS
- [How to sync S3 bucket data between global region and China region](storage/S3/data-transfer/Sync-Global-S3bucket-2-China.md)
  - [Data Transfer Hub: cross region / cross cloud OSS sync to S3](storage/S3/data-transfer/aws-data-replication-hub.md)
  - [S3 large files split and combine with DTH](storage/S3/data-transfer/s3_split_combine_DTH.md)
  - [Directly copy using aws S3 CLI](storage/S3/data-transfer/Directly-copy-using-aws-S3-CLI.md)
  - [amazon-s3-resumable-upload](storage/S3/data-transfer/amazon-s3-resumable-upload.md)
- [Cross region S3 file download and upload](storage/S3/data-transfer/scripts/crr-s3-download-upload.py)
- [RClone Quickstart](storage/S3/data-transfer/RClone-Quick-Start.md)
- [S3 trasnfer tool](https://github.com/aws-samples/amazon-s3-resumable-upload)
- [s3-benchmark-testing](https://github.com/liangruibupt/s3-benchmark-testing)
- [Synchronize S3 bucket contents with Amazon S3 Batch Replication](https://aws.amazon.com/blogs/aws/new-replicate-existing-objects-with-amazon-s3-batch-replication/)
- [将Amazon EC2到Amazon S3的数据传输推向100Gbps线速](https://aws.amazon.com/cn/blogs/china/pushing-the-data-transfer-from-amazon-ec2-to-amazon-s3-to-100gbps-line-speed/)

### S3 security and data protection
- [S3 disale TLS1.1 access or enforce TLS1.2 for in-transit encryption](storage/S3/security/S3-Disable-TLS1.1-Access.md)
- [S3 Protection](storage/S3/security/S3_protection.md)
- [How to Check S3 object integrity](storage/S3/security/check-integrity-of-s3-object.md)
- [How Trend Micro uses Amazon S3 Object Lambda to help keep sensitive data secure](https://aws.amazon.com/cn/blogs/storage/how-trend-micro-uses-amazon-s3-object-lambda-to-help-keep-sensitive-data-secure/)

### S3 storage management
- [Using S3 Intelligent-Tiering](storage/S3/storage-management/S3_Intelligent-Tiering.md)
- [S3 inventory usage](storage/S3/storage-management/s3-inventory.md)
- [Adding and removing object tags with S3 Batch Operations](https://aws.amazon.com/blogs/storage/adding-and-removing-object-tags-with-s3-batch-operations/)
- [如何在短时间里遍历 Amazon S3 亿级对象桶（原理篇）](https://aws.amazon.com/cn/blogs/china/how-to-traverse-amazon-s3-billion-object-buckets-in-a-short-time-principle/)

### S3 object access
- [S3 Web Explorer](storage/S3/object-access/s3explorer/README.md)
- [S3-Presign-URL](storage/S3/object-access/S3-Presign-URL.md)
  - [Embeded the image in html with S3-Presign-URL](storage/S3/object-access/scripts/s3_image_display.html)
- [S3 URI parse utility](storage/S3/object-access/scripts/s3uri_parse_utility.py)
- [Uploading to Amazon S3 directly from a web or mobile application](https://aws.amazon.com/cn/blogs/compute/uploading-to-amazon-s3-directly-from-a-web-or-mobile-application/)
- [使用 VPC Endpoint 从 VPC 或 IDC 内访问 S3](https://aws.amazon.com/cn/blogs/china/use-vpc-endpoint-access-from-vpc-or-idc-s3/)
- [Hosting Internal HTTPS Static Websites with ALB, S3, and PrivateLink](https://aws.amazon.com/blogs/networking-and-content-delivery/hosting-internal-https-static-websites-with-alb-s3-and-privatelink/)

### S3 updates
- [2024 reInvent S3 udpate](https://www.youtube.com/watch?v=pbsIVmWqr2M)
- [S3 support the dedicated local zone](https://aws.amazon.com/about-aws/whats-new/2024/12/amazon-s3-storage-classes-dedicated-local-zones/)

### EBS
- [How do I create a snapshot of an EBS RAID array](https://aws.amazon.com/premiumsupport/knowledge-center/snapshot-ebs-raid-array/)

- [EBS benchmark testing](https://github.com/liangruibupt/ebs-benchmark-testing)

### Storage Gateway
- [storage-gateway-demo and performance testing](https://github.com/liangruibupt/storage-gateway-demo)
- [How can I troubleshoot an S3AccessDenied error from my file gateway](https://aws.amazon.com/premiumsupport/knowledge-center/file-gateway-troubleshoot-s3accessdenied/)
- [How can I set up a private network connection between a file gateway and Amazon S3](https://aws.amazon.com/premiumsupport/knowledge-center/storage-gateway-file-gateway-private-s3/)
- [Resolve an internal error when activating my Storage Gateway](https://aws.amazon.com/premiumsupport/knowledge-center/storage-gateway-resolve-internal-error/)
- [手工激活在IDC内网的Storage Gateway](https://blog.bitipcman.com/activate-storage-gateway-without-public-http-network/)

### EFS and FSx or other shared file system
- [EFS Workshop for GCR](https://github.com/liangruibupt/amazon-efs-workshop)

- [Amazon FSx for Lustre or Amazon FSx for Windows File Server Workshop](storage/FSx/README.md)

- [Amazon FSx for Windows File Server file share on an Amazon EC2 Linux instance](https://docs.aws.amazon.com/fsx/latest/WindowsGuide/using-file-shares.html) You can mount an Amazon FSx for Windows File Server file share on an Amazon EC2 Linux instance that is either joined to your Active Directory or not joined.

- [goofys on AWS](https://github.com/kahing/goofys)

- [EFS Web Browser for list files and directory](https://aws.amazon.com/cn/blogs/china/building-a-serviceless-efs-file-browser/)

- [Global Region Simple File Manager for Amazon EFS](https://aws.amazon.com/solutions/implementations/simple-file-manager-for-amazon-efs/)


- [Deploying IPFS Cluster using AWS Fargate and Amazon EFS One Zone](https://aws.amazon.com/cn/blogs/containers/deploying-ipfs-cluster-using-aws-fargate-and-amazon-efs-one-zone/)

- [FSX Security Scan](https://aws.amazon.com/blogs/storage/securing-your-amazon-fsx-for-ontap-windows-share-smb-against-viruses/)

- [开源版JuiceFS on Amazon EKS 上的实践](https://aws.amazon.com/cn/blogs/china/practice-of-open-source-juicefs-on-amazon-eks/)
  
## Database
### RDS
#### RDS usage
- [Amazon Aurora MySQL Database Quick Start Reference Deployment](https://aws-quickstart.github.io/quickstart-amazon-aurora-mysql/)
  
- [RDS common questions](database/rds/RDS_common_questions.md)

- [AWS helps agents do more with your data](https://aws.amazon.com/cn/blogs/aws/aws-helps-agents-do-more-with-your-data/)
  
- [DB Proxy]
  - [Use Proxysql for RDS for MySQL or Aurora databases connection pool and Read/Write Split](database/rds/proxysql/serverless-proxysql.md)
  - [Proxy for PostgreSQL](database/rds/proxysql/proxy-for-postgeSQL.md)

- [AWS Bookstore Demo App - Purpose-built databases enable you to create scalable, high-performing, and functional backend infrastructures to power your applications](https://github.com/aws-samples/aws-bookstore-demo-app)

- [PostgreSQL Logging]
  - [如何使用 Amazon RDS for PostgreSQL 启用查询日志记录 query logging？](https://aws.amazon.com/cn/premiumsupport/knowledge-center/rds-postgresql-query-logging/)
  - [Working with RDS and Aurora PostgreSQL logs: Part 1](https://aws.amazon.com/blogs/database/working-with-rds-and-aurora-postgresql-logs-part-1/)
  - [Working with RDS and Aurora PostgreSQL logs: Part 2](https://aws.amazon.com/blogs/database/working-with-rds-and-aurora-postgresql-logs-part-2/)

- [RDS mysql max connections](https://aws.amazon.com/premiumsupport/knowledge-center/rds-mysql-max-connections/)

- [rds-postgresql ERROR: <module/extension> must be loaded via shared_preload_libraries](https://aws.amazon.com/premiumsupport/knowledge-center/rds-postgresql-resolve-preload-error/)

- [MySQL 手工分库分表]
  - [Amazon Aurora的读写能力扩展之ShardingSphere-Proxy篇](https://aws.amazon.com/cn/blogs/china/make-further-progress-shardingsphere-proxy-chapter-of-amazon-auroras-reading-and-writing-ability-expansion/)
  - [拓展 Aurora的读写能力之Gaea篇](https://aws.amazon.com/cn/blogs/china/make-further-progress-gaea-chapter-on-expanding-auroras-reading-and-writing-ability/)

- [Bytebase 是一个数据库 DevOps / CI/CD 协作平台（Database DevOps / Schema Change & Migration Platform）](https://bytebase.com/)
  - [Bytebase 一体化平台（Dev/Sec/Ops）](https://www.bytebase.com/database-devsecops/)
  - [Bytebase - Database as Code（schema 存 Git、CI/CD 发布）](https://www.bytebase.com/database-as-code/)
  - [Bytebase 为 Amazon Aurora MySQL 设置数据库变更管理](https://mp.weixin.qq.com/s/6InIjVCojuVdQc5j4OyBJg)
- [best-practices-for-working-with-amazon-aurora-serverless](https://aws.amazon.com/blogs/database/best-practices-for-working-with-amazon-aurora-serverless/)
- [Aurora launches instances in at least 3 AZ even if less are specified](https://github.com/hashicorp/terraform-provider-aws/issues/1111#)
- [rds-for-postgresql v.s aurora-postgresql](https://aws.amazon.com/blogs/database/is-amazon-rds-for-postgresql-or-amazon-aurora-postgresql-a-better-choice-for-me/)
#### RDS HA/DR, cross region, replication and backup
- [MySQL Cross Region Replica](database/rds/mysql/Cross-region-replica.md)

- [通过 Debezium and MSK Connect 一站式解决所有数据库 CDC 问题](https://aws.amazon.com/cn/blogs/china/introducing-amazon-msk-connect-stream-data-to-and-from-your-apache-kafka-clusters-using-managed-connectors/)

- [Cross vpc access RDS MySQL via VPC endpoint](database/rds/mysql/cross-vpc-access-mysql-via-endpoint.md)
- [Use Amazon RDS Proxy to provide access to RDS databases across AWS accounts](https://aws.amazon.com/blogs/database/use-amazon-rds-proxy-to-provide-access-to-rds-databases-across-aws-accounts/)

- [DB Snapshot cross region copy and backup cross region replication](database/rds/Cross-region-copy-and-replication.md)

- [QuickStart RDS PostgreSQL and backup](database/rds/PostgreSQL/QuickStart_PostgreSQL.md)

- [How-to-achive-postgreSQL-Table](database/rds/PostgreSQL/How-to-achive-postgreSQL-Table.md)

- [Amazon Aurora 故障恢复之降低DNS切换对应用影响篇](https://aws.amazon.com/cn/blogs/china/be-vigilant-in-times-of-peace-amazon-aurora-fault-recovery-reduces-the-impact-of-dns-switching-on-applications/)
- [Amazon Aurora 故障恢复不同JDBC Driver下的时延分析](https://aws.amazon.com/cn/blogs/china/be-vigilant-in-times-of-safety-amazon-aurora-fault-recovery-delay-analysis-under-different-jdbc-drivers/)
- [Amazon RDS Under the Hood: Multi-AZ](database/rds/mysql/Amazon-RDS-Multi-AZ-Under-the-Hood.md)
- - [使用 Amazon RDS for Oracle 配合 Oracle Active Data Guard 建立托管的灾难恢复与只读副本](https://aws.amazon.com/cn/blogs/china/managed-disaster-recovery-and-managed-reader-farm-with-amazon-rds/)
- [RDS MySQL Automated frequency backup](https://aws.amazon.com/premiumsupport/knowledge-center/rds-mysql-automated-backups/)
- [Deploy multi-Region Amazon RDS for SQL Server using cross-Region read replicas with a disaster recovery](https://aws.amazon.com/blogs/database/deploy-multi-region-amazon-rds-for-sql-server-using-cross-region-read-replicas-with-a-disaster-recovery-blueprint-part-1/)

#### RDS upgrade
- [Achieving minimum downtime for major version upgrades in Amazon RDS PostgreSQL](database/rds/PostgreSQL/Achieving-minimum-downtime-for-major-version-RDS-PostgeSQL-upgrades.md)

- [How to Migrate from Amazon RDS Aurora or MySQL to Amazon Aurora Serverless](https://medium.com/@souri29/how-to-migrate-from-amazon-rds-aurora-or-mysql-to-amazon-aurora-serverless-55f9a4a74078)

- [Aurora MySQL 5.6 upgrade blog](https://aws.amazon.com/blogs/database/upgrade-amazon-aurora-mysql-compatible-edition-version-1-with-mysql-5-6-compatibility/)
- [Minimum downtime Aurora MySQL5.6 upgrade using clone](https://aws.amazon.com/blogs/database/performing-major-version-upgrades-for-amazon-aurora-mysql-with-minimum-downtime/)
- [Moving to Graviton2 for Amazon RDS and Amazon Aurora databases](https://aws.amazon.com/blogs/database/key-considerations-in-moving-to-graviton2-for-amazon-rds-and-amazon-aurora-databases/)
- [Amazon RDS 多可用区集群结合 Amazon RDS Proxy 实现小版本升级秒级切换 ](https://aws.amazon.com/cn/blogs/china/amazon-rds-multi-az-clusters-combined-with-amazon-rds-proxy-enable-minor-version-upgrades-in-seconds/)
#### RDS Security
- [Managing postgresql users and roles](https://aws.amazon.com/blogs/database/managing-postgresql-users-and-roles/)


- [Securing sensitive data in Amazon RDS](https://aws.amazon.com/blogs/database/applying-best-practices-for-securing-sensitive-data-in-amazon-rds/)

- [MySQL validate_password plugin](database/rds/mysql/mysql_password_validation.md)

- [Encrypt the Unencrypted RDS](database/rds/PostgreSQL/unencrypted_db_to_encrypted.md)

- [Disable_RDS_encryption](database/rds/Disable_RDS_encryption.md)

- [RDS MySQL and Aurora MySQL Audit logs](https://aws.amazon.com/cn/blogs/database/configuring-an-audit-log-to-capture-database-activities-for-amazon-rds-for-mysql-and-amazon-aurora-with-mysql-compatibility/)

- [Connect to an Amazon RDS or Amazon Aurora instance using a federated user with AWS IAM Identity Center and IAM database authentication](https://aws.amazon.com/blogs/database/connect-to-an-amazon-rds-or-amazon-aurora-instance-using-a-federated-user-with-aws-iam-identity-center-and-iam-database-authentication/)

- [RDS PostgreSQL and Aurora PostgreSQL Audit](https://aws.amazon.com/premiumsupport/knowledge-center/rds-postgresql-pgaudit/) 
  - [pgaudit extention](https://docs.amazonaws.cn/en_us/AmazonRDS/latest/UserGuide/Appendix.PostgreSQL.CommonDBATasks.Extensions.html#Appendix.PostgreSQL.CommonDBATasks.pgaudit)
  
#### RDS Performance
- [Amazon Aurora Performance Assessment](https://d1.awsstatic.com/product-marketing/Aurora/RDS_Aurora_Performance_Assessment_Benchmarking_v1-2.pdf)
  - [Managing performance and scaling for Amazon Aurora MySQL](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/AuroraMySQL.Managing.Performance.html)
  - [Managing performance and scaling for Amazon Aurora PostgreSQL](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/AuroraPostgreSQL.Managing.html)
  - ["Too Many Connections" error when connecting to my Amazon Aurora MySQL instance](https://aws.amazon.com/premiumsupport/knowledge-center/aurora-mysql-max-connection-errors/)
  
- [Automate benchmark tests for Amazon Aurora PostgreSQL](https://aws.amazon.com/blogs/database/automate-benchmark-tests-for-amazon-aurora-postgresql/)

- [benchmarking-read-write-speed-on-amazon-aurora-classic-rds-and-local-disk](https://medium.datadriveninvestor.com/benchmarking-read-write-speed-on-amazon-aurora-classic-rds-and-local-disk-29500d9210da)

- [Amazon Aurora 压力测试](https://aws.amazon.com/cn/blogs/china/aurora-test/)

- [Aurora MySQL enhanced binlog to reduces the performance overhead of enabling binlog down to 13%](https://aws.amazon.com/blogs/database/introducing-amazon-aurora-mysql-enhanced-binary-log-binlog/)

### Graph Database
- [Neo4j-On-AWS](database/neo4j/Neo4j-On-AWS.md)

- [How to use the Neptune to Build Your First Graph Application](database/Neptune/workshop101)
- [利用Neptune图数据库构建工厂知识图谱实践](https://aws.amazon.com/cn/blogs/china/the-practice-of-using-neptune-graph-database-to-construct-plant-knowledge-map/)
- [Diagram-as-code using generative AI to build a data model for Amazon Neptune](https://aws.amazon.com/blogs/database/diagram-as-code-using-generative-ai-to-build-a-data-model-for-amazon-neptune/)
- [Neptune与开源Neo4j基于Pokec社交数据的性能测试和场景总结-163万用户和3062万关系边](https://aws.amazon.com/cn/blogs/china/performance-testing-and-scenario-summary-based-on-pokec-social-data/)

### ElastiCache
- [Building a fast session store for your online applications with Amazon ElastiCache for Redis](database/redis/session_store)

- [Database Caching Strategies Using Redis](database/redis/Database_Caching_Strategies_Using_Redis.md)

- [使用Redisson连接Amazon ElastiCache for redis 集群](https://aws.amazon.com/cn/blogs/china/connecting-amazon-elasticache-for-redis-cluster-using-redisson/?nc1=h_ls)

- [ElastiCache for Redis 慢日志可视化平台](https://aws.amazon.com/cn/blogs/china/build-elasticache-for-redis-slow-log-visualization-platform/)

- [RedisInsight 官方可视化工具](https://mp.weixin.qq.com/s/DSRCdzFpzNoBSbp2pvm1SA)

- [Amazon ElastiCache for Redis 分层存储](https://mp.weixin.qq.com/s/k4yYb5DtVNIB3DY4iwaZkg)

### Key-Value and Document
#### DynamoDB
- [DynamoDB labs](database/dynamodb/dynamodb-lab.md)
  
- [Migration and Replication]
  - [如何将我的 DynamoDB 表从一个 AWS 账户迁移到另一个账户](https://aws.amazon.com/cn/premiumsupport/knowledge-center/dynamodb-cross-account-migration/)
  - [Streaming Amazon DynamoDB data into a centralized data lake](https://aws.amazon.com/id/blogs/big-data/streaming-amazon-dynamodb-data-into-a-centralized-data-lake/)
  - [中国区与 Global 区域 DynamoDB 表双向同步](https://aws.amazon.com/cn/blogs/china/one-bridge-fly-north-south-china-and-global-area-dynamodb-table-two-way-synchronization1/)
  - [aws-dynamodb-cross-region-replication](https://github.com/aws-samples/aws-dynamodb-cross-region-replication)
  - [DynamoDB table initial migration from global to China](https://github.com/yizhizoe/dynamodb-init-migration)
  - [使用 Lambda 订阅Amazon DynamoDB 变更数据，并传输到Amazon OpenSearch，实现全文检索](https://aws.amazon.com/cn/blogs/china/use-lambda-to-subscribe-to-amazon-dynamodb-change-data-and-transmit-it-to-amazon-opensearch/)
  - [大规模 DynamoDB 表数据跨账号迁移指南](https://aws.amazon.com/cn/blogs/china/large-scale-dynamodb-table-data-cross-account-migration-guide/)

- [Security]
  - [Securing sensitive data in Amazon DynamoDB](https://aws.amazon.com/blogs/database/applying-best-practices-for-securing-sensitive-data-in-amazon-dynamodb/)

- [Performance]
  - [DynamoDB_Pagenation](database/dynamodb/DynamoDB_Pagenation.md)
  - [Understanding Amazon DynamoDB latency](https://aws.amazon.com/cn/blogs/database/understanding-amazon-dynamodb-latency/)

#### MongoDB and DocumentDB
- [Get-Start-DocumentDB](database/documentdb/Get-Start-DocumentDB.md)
  - [Program-with-DocumentDB](database/documentdb/Program-with-DocumentDB.md)

- [DocumentDB performance benchmark](https://www.mongodb.com/atlas-vs-amazon-documentdb/performance)

- [利用ChangeStream实现Amazon DocumentDB表级别容灾复制](https://mp.weixin.qq.com/s/B7UjLi7vAa8f8yzaAq71CQ)

- [Amazon DocumentDB（兼容 MongoDB）增加了对跨区域快照复制的支持](https://aws.amazon.com/cn/about-aws/whats-new/2020/07/amazon-documentdb-support-cross-region-snapshot-copy/)

- [带您玩转云原生文档数据库DocumentDB的地理空间](https://aws.amazon.com/cn/blogs/china/take-you-hand-in-hand-to-play-the-geographic-space-of-the-cloud-native-document-database-documentdb/)

- [Run full text search queries on Amazon DocumentDB](https://aws.amazon.com/blogs/database/run-full-text-search-queries-on-amazon-documentdb-data-with-amazon-elasticsearch-service/)

- [AWS 云上 MongoDB/DocumentDB 数据定期归档](https://aws.amazon.com/cn/blogs/china/regular-archiving-of-mongodb-documentdb-data-on-aws/)

### Time series
- [Amazon TimeStream Performance Testing](database/timestream/TimeStream-Performance-Testing.md)
- [Timestream Data Lab- Analytics using Amazon Timestream for InfluxDB](https://catalog.workshops.aws/workshops/18c320c6-bd72-4a95-9e93-c7d98f6d4c4f/en-US)

## Container
本地笔记按类型整理在 [container](container/README.md)：eks-cluster / eks-fargate / eks-security / ecs。

### EKS
[Serverless or Kubernetes on AWS](https://aws.amazon.com/architecture/serverless/serverless-or-kubernetes/)
#### EKS networking
- [关于Amazon EKS中Service和Ingress深入分析和研究](https://aws.amazon.com/cn/blogs/china/in-depth-analysis-and-research-on-service-and-ingress-in-amazon-eks/)
- [Exposing Kubernetes Applications via service and ingress resource](https://aws.amazon.com/blogs/containers/exposing-kubernetes-applications-part-3-nginx-ingress-controller/)
- [How do I expose the Kubernetes services running on my Amazon EKS cluster](https://repost.aws/knowledge-center/eks-kubernetes-services-cluster)
- [Network load balancing on Amazon EKS instance and ip type](https://docs.aws.amazon.com/eks/latest/userguide/network-load-balancing.html)

- [一文看懂 Amazon EKS 中的网络规划](https://aws.amazon.com/cn/blogs/china/understand-the-network-planning-in-amazon-eks-in-one-article/)
  
- [How do I use multiple CIDR ranges with Amazon EKS]
  - [Check your VPC setting](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_Subnets.html#vpc-resize)
  - [Add the additioal CIDR](https://aws.amazon.com/premiumsupport/knowledge-center/eks-multiple-cidr-ranges/)
  - [Amazon EKS now supports additional VPC CIDR blocks](https://aws.amazon.com/about-aws/whats-new/2018/10/amazon-eks-now-supports-additional-vpc-cidr-blocks/)
  - [EKS custom-networking optimizaiton](https://aws.github.io/aws-eks-best-practices/networking/ip-optimization-strategies/custom-networking.gif)
  - [EKS custom-networking](https://aws.github.io/aws-eks-best-practices/networking/custom-networking/)

- [Cluster networking for Amazon EKS worker nodes](https://aws.amazon.com/cn/blogs/containers/de-mystifying-cluster-networking-for-amazon-eks-worker-nodes/)

- [mutual TLS authentication for EKS Application](https://docs.aws.amazon.com/prescriptive-guidance/latest/patterns/configure-mutual-tls-authentication-for-applications-running-on-amazon-eks.html)

#### EKS practice
- [eks-workshop-greater-china](https://github.com/aws-samples/eks-workshop-greater-china)

- [EKS-Workshop-China](https://github.com/liangruibupt/EKS-Workshop-China)
  - [EKS in Beijing 3 AZ](container/eks-cluster/EKS_in_Beijing_3AZ.md)

- [Advanced EKS workshop](https://github.com/pahud/amazon-eks-workshop)
  - [EKS Multi-Tatent](https://aws.amazon.com/cn/blogs/china/computing-resources-of-eks-multi-tenant-management/)
  - [GenAI on EKS using NVIDIA GPU workshop](https://catalog.workshops.aws/genai-on-eks/en-US)

- [EKS Best Practices Guides](https://aws.github.io/aws-eks-best-practices/)

- [Windows pod in EKS](container/eks-cluster/Windows-pod-EKS.md)

- [Cell-Based Architecture for Amazon EKS](https://aws.amazon.com/solutions/guidance/cell-based-architecture-for-amazon-eks/)

- [EKS Managed Group]
  - [Overview](https://aws.amazon.com/blogs/containers/eks-managed-node-groups/)
  - [Quotas](https://docs.aws.amazon.com/eks/latest/userguide/service-quotas.html)
  - [Official doc](https://docs.aws.amazon.com/eks/latest/userguide/managed-node-groups.html)
  - [Cluster autoscaler](https://docs.aws.amazon.com/eks/latest/userguide/autoscaling.html#cluster-autoscaler)
  Managed node groups are managed using Amazon EC2 Auto Scaling groups, and are compatible with the Cluster Autoscaler. You can deploy the Cluster Autoscaler to your Amazon EKS cluster and configure it to modify your Amazon EC2 Auto Scaling groups.
  - [Vertical Pod Autoscaler](https://docs.aws.amazon.com/eks/latest/userguide/vertical-pod-autoscaler.html)
  - [Horizontal Pod Autoscaler](https://docs.aws.amazon.com/eks/latest/userguide/horizontal-pod-autoscaler.html)

#### DevOps on EKS
- [Install SSM Agent on Amazon EKS worker nodes by using Kubernetes DaemonSet](container/eks-cluster/Install-SSM-Agent-on-EKS-Worker-Node.md)

- [How can I check, scale, delete, or drain my worker nodes on EKS](https://aws.amazon.com/premiumsupport/knowledge-center/eks-worker-node-actions/)
- [DataDog for EKS control plane monitoring](https://docs.datadoghq.com/agent/kubernetes/control_plane/?tab=helm#EKS)
- [Exclusive Node from EKS ELB](container/eks-cluster/Exclusive_Node_from_ELB.md)
- [Securing Kubernetes with Private CA](container/eks-security/EKS-Certification.md)
- [Public container images mirror to China ECR solution](https://github.com/aws-samples/amazon-ecr-replication-for-pub-container-images)
- [Global to China 跨国企业 Kubernetes 应用跨境复制和部署方案](https://aws.amazon.com/cn/blogs/china/global-to-china-multinational-enterprise-kubernetes-application-cross-border-replication-and-deployment-solution/)
- [Application first delivery on Kubernetes with Open Application Model](https://aws.amazon.com/blogs/containers/application-first-delivery-on-kubernetes-with-open-application-model/)
- [Kubernetes Resource Model Operations on EKS](https://catalog.us-east-1.prod.workshops.aws/workshops/ccd3517b-74aa-4939-b161-40a889c3a5ec/en-US)

#### EKS Performance
- [Karpenter]
  - [Karpenter 实践：一种多 EKS 集群下的 Spot 实例中断事件处理总线设计](https://aws.amazon.com/cn/blogs/china/karpenter-practice-multi-eks-cluster-spot-instance-interrupts-event-processing-bus/)
  - [Karpenter 实践：使用 Spot 实例进行成本优化](https://aws.amazon.com/cn/blogs/china/kubernetes-node-elastic-scaling-open-source-component-karpenter-practice-cost-optimization-using-spot-instance/)
  - [Karpenter 实践：部署GPU推理应用](https://aws.amazon.com/cn/blogs/china/kubernetes-node-elastic-scaling-open-source-component-karpenter-practice-deploying-gpu-inference-applications/)
  - [EKS with KEDA HPA & Karpenter cluster autoscaler](https://github.com/aws-samples/amazon-eks-scaling-with-keda-and-karpenter)
  - [Reduce container startup time on Amazon EKS with Bottlerocket data volume](https://aws.amazon.com/cn/blogs/containers/reduce-container-startup-time-on-amazon-eks-with-bottlerocket-data-volume/)
### ECS
- [ECS workshop for china region](https://github.com/liangruibupt/aws-ecs-workshop-gcr)

- [ECS quick start demo workshop](https://ecs-cats-dogs.workshop.aws/en/)


- [How can I create an Application Load Balancer and then register Amazon ECS tasks automatically](container/ecs/ECS-Dynamic-Port-Mapping.md)

- [How can I a ECS service serve traffic from multiple port?](container/ecs/ECS-Dynamic-Port-Mapping.md)

- [How to launch tomcat server on ECS](container/ecs/tomcat)

- [graceful-shutdowns-with-ecs](https://aws.amazon.com/blogs/containers/graceful-shutdowns-with-ecs/)

- [Amazon ECS firelens]
  - [firelens examples](https://github.com/aws-samples/amazon-ecs-firelens-examples)
  - [firelens demo](container/ecs/ECS-FireLens.md)

  
### Fargate
- [Recursive Scaling Fargate with Amazon SQS](https://aws.amazon.com/blogs/architecture/design-pattern-for-highly-parallel-compute-recursive-scaling-with-amazon-sqs/)

- [aws-fargate-fast-autoscaler](https://github.com/aws-samples/aws-fargate-fast-autoscaler)

- [EKS on Fargate QuickStart](container/eks-fargate/EKSonFargate-QuickStart.md)

- [Run Selenium tests at scale using AWS Fargate](https://aws.amazon.com/cn/blogs/opensource/run-selenium-tests-at-scale-using-aws-fargate/)

### Istio, Envoy, App Mesh, Service discovery
- [AWS App Mesh Workshop](https://www.appmeshworkshop.com/introduction/what_is_appmesh/)

- [AWS App Mesh ingress and route enhancements](https://aws.amazon.com/blogs/containers/app-mesh-ingress-route-enhancements/)

- [Running microservices in Amazon EKS with AWS App Mesh and Kong](https://aws.amazon.com/blogs/containers/running-microservices-in-amazon-eks-with-aws-app-mesh-and-kong/)

- [EKS and CloudMap]
  - [Introducing AWS Cloud Map MCS Controller for K8s](https://aws.amazon.com/blogs/opensource/introducing-the-aws-cloud-map-multicluster-service-controller-for-k8s-for-kubernetes-multicluster-service-discovery/)
  - [Cross Amazon EKS cluster App Mesh using AWS Cloud Map](https://aws.amazon.com/cn/blogs/containers/cross-amazon-eks-cluster-app-mesh-using-aws-cloud-map/)
  - [Cloud Map for serverless applications](https://aws.amazon.com/blogs/opensource/aws-cloud-map-service-discovery-serverless-applications/)

### ECR
- [ecr-cross-region-replication](https://github.com/aws-samples/amazon-ecr-cross-region-replication)

- [ECR Sync up from global from China and ECS Service Discovery](container/ecs/ECR-Sync-and-ECS-Service-Discovery.md)
## DevOps
### Management
- [AWS Management Tool stack workshop](https://workshop.aws-management.tools/)

- [How to make the Trust Advisor Check automatically](devops/trust-advisor)
- [Create temporary sandbox environments with configurable security and spend monitoring controls](https://docs.aws.amazon.com/zh_cn/solutions/latest/innovation-sandbox-on-aws/solution-overview.html)

[AWS Well-Architected]
  - [AWS Well-Architected labs](https://wellarchitectedlabs.com/)
  - [AWS Well-Architected Labs in Chinese](http://wa.bwcx.me/)
  - [AWS Well-Architected Agent SKILL](https://github.com/aws-samples/sample-aws-resilience-skill/tree/master/aws-well-architected-review)
  - [Resilience and Seucirty - SSR KPI 实操指南(Quick Apps版本 + Desktop版本)](https://amzn-chn.feishu.cn/docx/FnDldUD4fo8jnQx7wBxckSMAn8e)


[Organizing Your AWS Environment Using Multiple Accounts]
  - [Organizing Your AWS Environment Using Multiple Accounts Whitepaper](https://docs.aws.amazon.com/whitepapers/latest/organizing-your-aws-environment/organizing-your-aws-environment.html)
  - [Landing Zone example](https://github.com/clouddrove/cloudformation-aws-landing-zone)
  - [Landing Zone plus - Cloud Foundations](https://aws.amazon.com/cn/blogs/china/fast-build-a-secure-compliant-and-well-architected-multi-account-organization-in-cloud-environment/)
  - [ Deploy a multi-account cloud foundation to support highly-regulated workloads and complex compliance requirements](https://github.com/awslabs/landing-zone-accelerator-on-aws)
  - [Cloud Foundation Whitepaper](https://docs.aws.amazon.com/whitepapers/latest/establishing-your-cloud-foundation-on-aws/capabilities.html)


  - [AWS Services Autoscaling](devops/cloudwatch/AWS-Service-Autoscaling.md)

### Systems Manager
- [Query for AWS Regions, Endpoints, and More Using AWS Systems Manager Parameter Store](https://aws.amazon.com/blogs/aws/new-query-for-aws-regions-endpoints-and-more-using-aws-systems-manager-parameter-store/)

```
aws ssm get-parameters-by-path --path /aws/service/global-infrastructure/regions --output json --profile us-east-1 --region us-east-1 | jq '.Parameters[].Name'

aws ssm get-parameters-by-path --path /aws/service/global-infrastructure/regions --output json --profile us-east-1 --region us-east-1 | jq '.Parameters[].Name' | wc -l
```

- [ssm-connection-lost-status](https://aws.amazon.com/premiumsupport/knowledge-center/ssm-connection-lost-status/)

- [Session-manager QuickStart](EC2/instance-operations/Session-manager.md)

- [Manage private EC2 instances without internet access](https://aws.amazon.com/premiumsupport/knowledge-center/ec2-systems-manager-vpc-endpoints/?nc1=h_ls)

### CI/CD
- [CodeCommit](devops/codecommit/getstart-codecommit.md) and - [CodeCommit setup](devops/codecommit/codecommit-setup.md)

- [Codebuild Get Start](devops/codebuild/codebuild-get-start.md)

- [CodePiple Workshop](devops/codepipeline/README.md)

#### Serverless CICD
- [Serverless CI/CD based on Jenkins](https://github.com/aws-samples/aws-serverless-workshop-greater-china-region/tree/master/Lab8B-CICD-Jenkins)

- [Lambda CICD with Jenkins and CodeBuild and CodeDeploy](https://github.com/aws-samples/aws-serverless-workshop-greater-china-region/tree/master/Lab8B-CICD-Jenkins)

- [AWS Serverless CI/CD hands on lab](devops/serverless-cicd/README.md)

#### Container CICD
- [在 AWS 中国区 EKS 上以 GitOps 方式构建 CI/CD 流水线](https://aws.amazon.com/cn/blogs/china/build-ci-cd-pipeline-in-gitops-on-aws-china-eks/)
- [关于Amazon EKS基于Gitlab的CICD实践](https://aws.amazon.com/cn/blogs/china/about-amazon-eks-gitlab-based-cicd-practice-one-gitlab-deployment-and-configuration/)

### Monitoring and Tracing
- [X-Ray in AWS China region](https://github.com/liangruibupt/aws-xray-workshop-gcr)

- [AWS DevOps Management Observability workshop](devops/devops-observability/README.md)

- [Accessing the AWS Health API](devops/personal-health-dashboard/Accessing-the-AWS-Health-API.md)

- [一键部署在钉钉群里自动创建 AWS Support Case 无服务器解决方案](https://www.amazonaws.cn/en/solutions/ipc-ai-saas-solution/)
  - [Event Bridge rule to capture EC2 status change & AWS health event in different AWS region](https://github.com/Chris-wa-He/AWS-crossRegion-eventBridge)


- [SMS notification for AWS health event](https://github.com/aws/aws-health-tools/tree/master/sms-notifier)

- [Add alarms-in-batches for ec2 on cloudwatch](https://aws.amazon.com/cn/blogs/china/add-alarms-in-batches-for-ec2-on-cloudwatch/)
  - [Use tags to create and maintain Amazon CloudWatch alarms for Amazon EC2 instances](https://aws.amazon.com/blogs/mt/use-tags-to-create-and-maintain-amazon-cloudwatch-alarms-for-amazon-ec2-instances-part-1/)
  - [Automatically create a set of CloudWatch alarms with tagging](https://github.com/aws-samples/amazon-cloudwatch-auto-alarms)
  - [监控告警一点通：在CloudWatch上为 EC2批量添加告警](https://aws.amazon.com/cn/blogs/china/add-alarms-in-batches-for-ec2-on-cloudwatch/)
  - [企业微信、钉钉接收 Amazon CloudWatch 告警](https://aws.amazon.com/cn/blogs/china/enterprise-wechat-and-dingtalk-receiving-amazon-cloudwatch-alarms/)
    - [一键部署企业微信，钉钉，飞书，Slack 告警](https://github.com/Chris-wa-He/AWS-Lambda-notifier)
    - [一键部署Telegram 告警](https://github.com/Chris-wa-He/AWS-Lambda-notifier/tree/Telegram-notifier)

- [Monitor using Prometheus and Grafana](https://www.eksworkshop.com/intermediate/240_monitoring/) Here is how to deploy Grafana on EKS
- [Set up cross-region metrics collection for Amazon Managed Service for Prometheus workspaces](https://aws.amazon.com/blogs/opensource/set-up-cross-region-metrics-collection-for-amazon-managed-service-for-prometheus-workspaces/)
- [Create cross-account, custom Amazon Managed Grafana dashboards for Amazon Redshift](https://aws.amazon.com/blogs/big-data/create-cross-account-custom-amazon-managed-grafana-dashboards-for-amazon-redshift/)

- [Datadog integration with AWS China](https://docs.datadoghq.com/integrations/amazon_web_services/?tab=accesskeysgovcloudorchinaonly)
- [Grafana and CloudWatch integration]
  - [Grafana AWS CloudWatch data source](https://grafana.com/docs/grafana/latest/datasources/aws-cloudwatch/)
  - [Grafana cloudwatch plugin](https://grafana.com/grafana/plugins/cloudwatch/)

[Quota Monitor on AWS](https://aws.amazon.com/solutions/implementations/quota-monitor/)

### Logging
- [How to send CloudWatch logs to S3](devops/cloudwatch/How-to-send-logs-to-S3.md)

- [Central Logging on AWS](analytics/central-logging)

- [How to stream logs from CloudWatch logs to Splunk](devops/cloudwatch/CloudWatch-logs-to-splunk.md)

- [Log Hub]
  - [Log Hub for EKS](https://aws.amazon.com/cn/blogs/china/use-the-log-hub-solution-to-collect-logs-in-an-amazon-eks-cluster-environment/)
  - [Log Hub for WAF](https://aws.amazon.com/cn/blogs/china/aws-waf-deployment-guide-4-using-the-log-hub-automatic-deployment-solution-for-waf-security-operations/)

### Change configuration
- [AWS AppConfig Workshop](devops/appconfig)

- [AWS Config for resource housekeeping and cost optimization](https://aws.amazon.com/blogs/mt/aws-config-best-practices/)

- [Community Config Rules](https://github.com/awslabs/aws-config-rules)
  - [AWS Config related blogs](https://aws.amazon.com/blogs/security/tag/aws-config/)

- [Create a Lambda Function for a Cross-Account Config Rule](security/threat-detection-and-compliance/aws-config/Cross-Account-Lambda-Config-Rule.md)

- [How-to-get-public-resources](security/threat-detection-and-compliance/aws-config/How-to-get-public-resources.md)

- [Collecting AWS networking information in large multi-account environments](https://aws.amazon.com/blogs/networking-and-content-delivery/collecting-aws-networking-information-in-large-multi-account-environments/)
- [Find Public IPs of Resources – Use AWS Config for Vulnerability Assessment](https://aws.amazon.com/blogs/architecture/find-public-ips-of-resources-use-aws-config-for-vulnerability-assessment/)
- [service-screener - evaluate their AWS service configurations](https://github.com/aws-samples/service-screener-v2)
  
### Developer
- [CSV tools](https://github.com/secretGeek/AwesomeCSV)

- [Python GUI lib](https://mp.weixin.qq.com/s/sqXCSgrMMcXCA1lxbAucsA)
- [VSCode Web](https://code.visualstudio.com/docs/setup/vscode-web)
- [打造云端 IDE：VSCode Server 在 AWS 上的一键部署指南 | Amazon Web Services](https://aws.amazon.com/cn/blogs/china/building-a-cloud-ide-a-one-click-deployment-guide-for-vscode-server-on-aws/)
- [What does :-1 mean in python](EC2/instance-operations/What-does-list-indexing-in-python.md)

### Infra as Code

- [How to migrate global cloudformation to China reigon?](xaas/Global-Cloudformation-Migrate-to-China.md)

- [Terraform_Demo](devops/terraform/Terraform_Demo.md)

- [CloudFormation Stack Set](devops/cloudformation/Stackset.md)

- [AWS Cloud Control API QuickStart](xaas/CloudControlAPI.md)

- [Terraform Init 加速方案配置](https://help.aliyun.com/zh/terraform/terraform-init-acceleration-solution-configuration)

## Integration
### Queue, notification
- [How to build Amazon SNS HTTP Subscription?](integration/SNS/SNS-HTTP-Subscription.md)
- [SNS Basic Example](integration/SNS/SNS_basic_usage.md)

- [SQS quick start demo for Standard Queue and JMS](integration/SQS)

- [Sent message to SQS queue using Lambda](integration/SQS/lambda-sqs-sentmsg.js)

### Call Center
- [Use the Amazon Connect to call out the mobile phone](integration/Connect/Using-Amazon-Connect-call-mobile-phone.md)

- [Automotive Call Center Services Solution Using Amazon Connect](https://aws.amazon.com/blogs/industries/automotive-call-center-services-solution-using-amazon-connect-by-wirelesscar/)

- [Defending Against SMS Pumping: New AWS Features to Help Combat Artificially Inflated Traffic](https://aws.amazon.com/blogs/messaging-and-targeting/defending-against-sms-pumping-new-aws-features-to-help-combat-artificially-inflated-traffic/)

### MQ
- [AmazonMQ-Workshop](integration/MQ/AmazonMQ-Workshop.md)
  - [Automate RabbitMQ configuration in Amazon MQ](https://docs.aws.amazon.com/prescriptive-guidance/latest/patterns/automate-rabbitmq-configuration-in-amazon-mq.html)
  - consumer_timeout Amazon RabbitMQ 不支持修改
  - [Jenkins 与 RabbitMQ集成]
    - [Jenkins 与 RabbitMQ集成 一](https://www.jianshu.com/p/c8582ea94783)
    - [Jenkins 与 RabbitMQ集成 二](https://www.jianshu.com/p/3fb98aaf9af2)
    - [Jenkins plugin to connect RabbitMQ then consume messages in queue](https://github.com/jenkinsci/rabbitmq-consumer-plugin)
    - [RabbitMQ Jenkins build trigger](https://plugins.jenkins.io/rabbitmq-build-trigger)

### Email
- [Amazon Simple Email Service SES Usaga](integration/SES/SES-Usage.md)

## Media
### Video on Demand
- [Video on Demand on AWS](media/mediaconvert)

### Video Streaming
- [无服务器直播解决方案](https://www.amazonaws.cn/solutions/serverless-video-streaming/)

- [Open source web conferencing solution - Jitsi](https://aws.amazon.com/cn/blogs/opensource/getting-started-with-jitsi-an-open-source-web-conferencing-solution/)

- [Unreal Engine 像素流送在g4dn上实现容器化部署实践](https://aws.amazon.com/cn/blogs/china/practice-of-container-deployment-of-unreal-engine-pixel-streaming-on-g4dn-i/)

## Mobile
### Mobile app development
- [Tutorial: Intro to React – React](https://reactjs.org/tutorial/tutorial.html)
- [在中国区 AWS 上使用 Amplify 开发离线应用的使用心得](https://aws.amazon.com/cn/blogs/china/experience-in-using-amplify-developing-offline-applications-on-aws-in-china/)
- [Amazon Device Farm MCP Server实战指南](https://aws.amazon.com/cn/blogs/china/cloud-ai-mobile-testing-new-era-amazon-device-farm-mcp-server-practical-guide/)

### GraphQL - AppSync
- [AppSync-Workshop](database/appsync/AppSync-Workshop.md)

## Business continuity
### Backup
- [Backup FAQ](dr_ha/backup/Backup_FAQ.md)

### DR
- [Understand resiliency patterns and trade-offs to architect efficiently in the cloud](https://aws.amazon.com/cn/blogs/architecture/understand-resiliency-patterns-and-trade-offs-to-architect-efficiently-in-the-cloud/)
- [AWS Fault Isolation Boundaries](https://docs.aws.amazon.com/whitepapers/latest/aws-fault-isolation-boundaries/aws-service-types.html)

- [Building a disaster recovery site on AWS for workloads on Google Cloud]
  - [Part 1](https://aws.amazon.com/blogs/storage/building-a-disaster-recovery-site-on-aws-for-workloads-on-google-cloud-part-1/)
  - [Part 2](https://aws.amazon.com/blogs/storage/building-a-disaster-recovery-site-on-aws-for-workloads-on-google-cloud-part-2/)

- [resiliency-analyser](https://github.com/aws-samples/resiliency-analyser)
- [ec2-reachability](http://ec2-reachability.amazonaws.com/)

- [Reducing the Scope of Impact with Cell-Based Architecture](https://docs.aws.amazon.com/wellarchitected/latest/reducing-scope-of-impact-with-cell-based-architecture/reducing-scope-of-impact-with-cell-based-architecture.html)
- [依托亚马逊云科技构建韧性应用](https://aws.amazon.com/cn/blogs/china/build-resilient-applications-with-aws/)
  
### Resilience
- [Verify the resilience of your workloads using Chaos Engineering](https://aws.amazon.com/cn/blogs/architecture/verify-the-resilience-of-your-workloads-using-chaos-engineering/)
- [用Q CLI进行智能韧性测试](https://aws.amazon.com/cn/blogs/china/conducting-intelligent-chaos-engineering-experiments-with-the-amazon-q-developer-cli/)
  - [Beyond Traditional Resilience: Revolutionizing Resilience Testing with Amazon Q](https://catalog.us-east-1.prod.workshops.aws/workshops/1d64fc33-a113-4cfa-9348-92c777506647/en-US)
- [针对多AZ部署的系统，推荐采用 ARC zonal shift /zonal autoshift 进行快速切换，这是经过AWS自身服务进行了充分验证的措施: Application Load Balancer, Network Load Balancer, Amazon EKS, EC2 Auto Scaling Groups]
  - [Zonal Shift 不直接作用于单个 EC2 实例，而是通过 EC2 Auto Scaling Group (ASG) 来实现对 EC2 工作负载的 AZ 流量转移]
  - [Zonal Autoshift 在上述资源支持的基础上，还必须配置 Practice Run（演练）]
  - [Using zonal shift with Amazon EC2 Auto Scaling](https://aws.amazon.com/blogs/compute/using-zonal-shift-with-amazon-ec2-auto-scaling/)
- [基于 Amazon Q Developer CLI 进行智能混沌工程实验](https://aws.amazon.com/cn/blogs/china/conducting-intelligent-chaos-engineering-experiments-with-the-amazon-q-developer-cli/)
  
## Game
### GameLift
- [unreal engine game server]
  - [Add Amazon GameLift to an unreal engine game server project - Amazon GameLift](https://docs.aws.amazon.com/gamelift/latest/developerguide/integration-engines-setup-unreal.html)
  - [Host Unreal Engine UE Game on GameLift](https://aws.amazon.com/blogs/gametech/amazon-gamelift-integration-with-unreal-engine-new-youtube-video-series-launch/)


## SAP
### HA/DR
- [SAP云上自适应跨可用区高可用方案](https://aws.amazon.com/cn/blogs/china/adaptive-high-availability-solution-across-availability-zones-on-sap-cloud/)
- [基于CloudEndure的新一代云上一键灾备解决方案与最佳实践](https://aws.amazon.com/cn/blogs/china/one-click-cloud-preparedness-solutions-and-best-practices-based-on-cloudendure/)

## Office and business application
### Workspaces - VDI
- [How to Enable Multi-Factor Authentication for AWS Services by Using AWS Microsoft AD and On-Premises Credentials](https://aws.amazon.com/blogs/security/how-to-enable-multi-factor-authentication-for-amazon-workspaces-and-amazon-quicksight-by-using-microsoft-ad-and-on-premises-credentials/)
### AI in the office
- [minimax office  skills](https://github.com/MiniMax-AI/skills?tab=readme-ov-file)
- [Frontend Slides creating stunning, animation-rich HTML presentations — from scratch or by converting PowerPoint files](https://github.com/zarazhangrui/frontend-slides)
- [Beatiful HTML presentation template](https://github.com/zarazhangrui/beautiful-html-templates)


## Metaverse
- [possibilities-of-healthcare-in-the-metaverse](https://www.forbes.com/sites/bernardmarr/2022/02/23/the-amazing-possibilities-of-healthcare-in-the-metaverse/?sh=25555f319e5c)
- [life-sciences-in-the-metaverse](https://www.jdsupra.com/legalnews/life-sciences-in-the-metaverse-a-new-7682087/)


## Automotive
- [Software Define Vechile - SDV]
  - [soafee aws iotfleetwise demo](https://github.com/aws-samples/demo-soafee-aws-iotfleetwise)
  - [在AWS上构建基于SOAFEE的云原生软件定义汽车实践](https://aws.amazon.com/cn/blogs/china/build-cloud-native-software-based-on-soafee-on-aws-to-define-automobile-practice/)
  - [A Cloud-Native Environment for Distributed Automotive Software Development](https://aws.amazon.com/cn/blogs/industries/a-cloud-native-environment-for-distributed-automotive-software-development/)
  - [Simulating Automotive E/E Architectures in AWS – Part 1: Accelerating the V-Model](https://aws.amazon.com/blogs/industries/simulating-automotive-e-e-architectures-in-aws-part-1-accelerating-the-v-model/)
  - [Simulating Automotive E/E Architectures in AWS Part 2: Solution in Action](https://aws.amazon.com/blogs/industries/simulating-automotive-e-e-architectures-in-aws-part-2-solution-in-action/)
  - [Automotive Demo Lab](https://w.amazon.com/bin/view/AWS_WWSO/IST/Innovation_Prototyping_Lab_SJC25/about/demonstrators)
  - [揭秘安卓 AOSP 系统构建提速 50%](https://developer.volcengine.com/articles/7343872243241320475)
  - [车载以太网为什么要用SOME/IP？](https://mp.weixin.qq.com/s/m6kEXCkWpHnKq4hU51kNqQ)
  - [How BMW uses AWS to scale and automate SDV with virtual ECUs](https://aws.amazon.com/blogs/industries/how-bmw-uses-aws-to-scale-and-automate-sdv-with-virtual-ecus/)
  - [The AWS Architecture Behind BMW Operating System 9: How the Cloud Supports the Latest in Customized In-Car Connectivity](https://aws.amazon.com/solutions/case-studies/bmw-software-defined-vehicles/)
  - [AWS and Qualcomm Software-Defined Vehicle demonstrator for Cloud-Native Snapdragon Digital Chassis development](https://aws.amazon.com/cn/blogs/industries/aws-and-qualcomm-software-defined-vehicle-demonstrator-for-cloud-native-snapdragon-digital-chassis-development/)
  - [借助 AWS Graviton 实现 Android Automotive 虚拟化，打造高效虚拟化车载系统](https://aws.amazon.com/cn/blogs/china/using-aws-graviton-to-virtualize-android-automotive-and-build-efficient-virtualized-in-vehicle-systems/)
  
- [Autonomous Driving]
  - [ADDF is a collection of modules, deployed using the SeedFarmer orchestration tool. ADDF modules enable users to quickly bootstrap environments](https://github.com/awslabs/autonomous-driving-data-framework)
  - [Develop and deploy a customized workflow using Autonomous Driving Data Framework (ADDF) on AWS](https://aws.amazon.com/blogs/industries/develop-and-deploy-a-customized-workflow-using-autonomous-driving-data-framework-addf-on-aws/)
  - [详解智能驾驶的功能与场景体系](https://mp.weixin.qq.com/s/GRB0YT1WDUuLL4b6Tfslrw)
  - [Deploy and Visualize ROS Bag Data on AWS](https://aws.amazon.com/blogs/architecture/field-notes-deploy-and-visualize-ros-bag-data-on-aws-using-rviz-and-webviz-for-autonomous-driving/)
    - [Scene Intelligence with Rosbag on AWS](https://aws.amazon.com/solutions/implementations/scene-intelligence-with-rosbag-on-aws/)
    - [Autonomous Driving Data Service with Rosbag on EKS](https://github.com/aws-samples/amazon-eks-autonomous-driving-data-service)
  - [在中国区部署 SIMPHERA Architecture](https://aws.amazon.com/cn/blogs/china/deploying-simphera-architecture-in-china/)
  - [理想汽车过去一年发表的16篇智驾及AI应用相关论文](https://mp.weixin.qq.com/s/3rkJpmbOsknIrgl6dKlwJw)
  - [Accelerating AI/ML development at BMW Group with Amazon SageMaker Studio](https://aws.amazon.com/cn/blogs/machine-learning/accelerating-ai-ml-development-at-bmw-group-with-amazon-sagemaker-studio/)
  - [AD Insight Hub](https://aws.amazon.com/cn/blogs/china/insight-hub-end-to-end-solution-addressing-data-challenges/)

- [Vechile Data Plantform - VDP]
  - [BMW Cloud Data Hub: A reference implementation of the modern data architecture on AWS](https://aws.amazon.com/blogs/industries/bmw-cloud-data-hub-a-reference-implementation-of-the-modern-data-architecture-on-aws/)
  - [Advanced Vechile Data Plantform - VDP with Kafka, Redshift, Flink](https://aws.amazon.com/cn/blogs/china/build-a-reliable-data-governance-model-based-on-aws-data-analysis-services/)

- [Connected Mobility Services - CMS]
  - [一图读懂强制性国家标准GB 44495—2024《汽车整车信息安全技术要求》](https://www.miit.gov.cn/jgsj/zbys/qcgy/art/2024/art_f54547486cf94a34934802668e8f5e3f.html)
  - [Designing Next Generation Vehicle Communication with AWS IoT Core and MQTT](https://docs.aws.amazon.com/whitepapers/latest/designing-next-generation-vehicle-communication-aws-iot/designing-next-generation-vehicle-communication-aws-iot.html)
  - [GSMA’s SAS-SM](https://aws.amazon.com/blogs/industries/implementing-a-gsma-compliant-remote-sim-provisioning-workload-on-aws/)
  - [AutoMQ integraion with S3 Tables and Iceberg](https://github.com/AutoMQ/automq/wiki/Introducing-AutoMQ-Table-Topic:-Seamless-Integration-with-S3-Tables-and-Iceberg)
  - [BMW Connected Drive Migration Case](https://aws.amazon.com/solutions/case-studies/bmw-group-migration/)
  - [汽车服务图谱增强检索方案](https://aws.amazon.com/cn/blogs/china/automotive-services-graphrag/)
  - [车联网 AIoT 管理控制台](https://aws.amazon.com/cn/blogs/china/vehicle-internet-of-things-aiot-management-console/)
  - [Real-Time Geo-Fencing and Automate Alert Triage with Agentic AI](https://studio.us-east-1.prod.workshops.aws/workshops/c05fdfcb-fb8b-4a89-a0b5-3c6bd78dc9)

- [Smart Cockpit]
  - [Building the Future of In-Vehicle Experiences with AWS Generative AI Solutions: A Strategic Overview](https://aws.amazon.com/blogs/industries/building-the-future-of-in-vehicle-experiences-with-aws-generative-ai-solutions/)
  - [Small Language Model on vehicle](https://aws.amazon.com/blogs/industries/software-defined-vehicles-genai-iot-the-path-to-ai-defined-vehicles/)

- [Battery and Charging]
  - [Battery Passport on AWS 技术方案](https://aws.amazon.com/blogs/industries/building-a-battery-passport-on-aws-part-1/)
  - [Electric Vehicle Battery Health Prediction on AWSElectric Vehicle Battery Health Prediction on AWS](https://aws.amazon.com/solutions/guidance/electric-vehicle-battery-health-prediction-on-aws/)
  - [Battery Digital Twin: The Future of Battery Intelligence](https://aws.amazon.com/blogs/industries/battery-digital-twin-the-future-of-battery-intelligence/)
  - [Singapore’s EVe harnesses the power of data](https://aws.amazon.com/blogs/publicsector/singapores-eve-harnesses-the-power-of-data-with-help-from-ntt-data-aws/)
  
## HealthCare and Life Science
  - [Solutions for Healthcare, Life Sciences, and Genomics](https://aws.amazon.com/solutions/health/?nc=sn&loc=1&dn=he)
  - [AWS re:Invent 2025: A transformative moment for healthcare and life sciences](https://aws.amazon.com/blogs/industries/aws-reinvent-2025-a-transformative-moment-for-healthcare-and-life-sciences/)
    
  - [Drug Discovery and R&D]
    - [CDD and AIDD - Protein Folding and Design]
      - [AWS Batch Architecture for Protein Folding and Design](https://github.com/aws-solutions-library-samples/aws-batch-arch-for-protein-folding)
      - [基于 Alphafold2 一键构建云上高可用蛋白质结构预测平台](https://aws.amazon.com/cn/blogs/china/one-click-construction-of-a-highly-available-protein-structure-prediction-platform-on-the-cloud-part-one/)
      - [ESM3 - flagship multimodal protein generative model; ESM C - best protein representation learning model](https://github.com/evolutionaryscale/esm)
      - [AI快速生成全新抗体设计图](https://mp.weixin.qq.com/s/ynoIwDfE-gs2nMvI3i14jw)
      - [利用 RFdiffusion + ProteinMPNN + ESMFold 自动设计出一批新的 Herceptin 重链 CDR 变体，并筛选出结构最可信、最值得做湿实验验证的候选序列](https://github.com/aws-samples/aws-healthcare-lifescience-ai-ml-sample-notebooks/blob/main/workshops/AI_Driven_Protein_Analysis/2-protein-design.ipynb)
      - [Accelerating the Design of Candidate Drugs Using Amazon SageMaker with Nimbus Therapeutics](https://aws.amazon.com/cn/solutions/case-studies/nimbus-therapeutics/)
    - [Drug Discovery Workflows]
      - [AWS HealthOmics - End to End workshop](hcls/amazon_omics/amazon-omics-workshop.md)
      - [Drug Discovery Workflows for AWS HealthOmics](https://github.com/aws-samples/drug-discovery-workflows)
      - [Migration & Storage of Sequence Data with AWS HealthOmics](https://aws.amazon.com/solutions/guidance/migration-and-storage-of-sequence-data-with-aws-healthomics/)
      - [NONMEM + PsN + MPICH on Parallel Cluster 构建云端药代动力学/药效学建模及数据分析流程](https://aws.amazon.com/cn/blogs/china/building-cloud-based-pk-pd-modelling-and-data-analysis-process-with-nonmem-psn-and-amazon-parallelcluster/)
    - [Statistical Compute Environment using R]
      - [Deploying a Statistical Compute Environment using R on Amazon EKS](https://aws.amazon.com/blogs/industries/deploying-a-statistical-compute-environment-using-r-on-amazon-eks/)
  - [Data Analysis]
    - [R&D data lake]
      - [Build a genomics data lake on AWS using Amazon EMR](https://aws.amazon.com/cn/blogs/industries/build-a-genomics-data-lake-on-aws-using-amazon-emr-part-1/)
    - [Commerical Data lake]
  - [GenAI in Life Sciences]
    - [Empowering biomedical discovery with AI agents](https://www.cell.com/cell/fulltext/S0092-8674(24)01070-5)
    - [Healthcare and Life Sciences Agent Catalog](http://hcls-agents-catalog-ui-app-blue-1955574525.us-west-2.elb.amazonaws.com/)
    - [Life Sciences Innovation with Agentic AI](https://aws.amazon.com/blogs/industries/accelerating-life-sciences-innovation-with-agentic-ai-on-aws/)
    - [Claude for Life Sciences](https://www.anthropic.com/news/claude-for-life-sciences)
    - [Nexus-AI](https://nexus-ai.epochx.cn/)
      - [Nexus AI 产品汇报 v0.3.29：AI Agent 全生命周期运营平台](ai-ml/chatgpt/agent/nexus_ai/nexus-ai-v0.3.29-product-briefing.html) - 智造 / 装配 / 自驱 / 复利 / 善治五层能力与数字分身，整套部署在客户自有 AWS 账户；两个客户案例（已有应用改造托管、已有 Agent 迁移开放）
    - [临床招募 AI Agent Demo 方案概览](https://nexus-ai-event-workspace-2026.s3.amazonaws.com/f1d592f6-5c39-46e1-afc5-ef5e94c0cf69/0be8d6f8-9b30-4516-b002-2a4ffe62dff0/demo_overview.html)
      - Demo 1: 智能患者-试验匹配 Agent
      - Demo 2: 患者预筛选对话 Agent
      - Demo 3: 试验方案智能解析 Agent
      - Demo 4: 多Agent协作招募工作流
      - Demo 5: 语音招募助手 (BidiAgent)
    - [Medical Insights Hub]
      - [Deployment guide - medical-insights-hub](https://amzn-chn.feishu.cn/file/IyyobyL1RoEGc3x5nKicUjJynUC)
    - [Medical Deep Insights]
      - [Backend deployment - medical-deep-insights](https://amzn-chn.feishu.cn/file/Bwobb9WVBofQd2xJycBcvfOunXb)
      - [Frontend deployment - medical-deep-insight-agents](https://amzn-chn.feishu.cn/file/XgrAbi0UDoLm4TxH40ecsiosnXc)
  - [LS and HC Compliance]
    - [Open source PACS (picture archiving and communication system) solution - part1](https://aws.amazon.com/cn/blogs/opensource/running-dicoogle-an-open-source-pacs-solution-on-aws-part-1/)
    - [Open source PACS (picture archiving and communication system) solution - part2](https://aws.amazon.com/blogs/opensource/running-dicoogle-an-open-source-pacs-solution-on-aws-part-2/)

## Retail and ECommerce
### 快时尚电商行业智能体设计思路与应用实践
- [1. 借助超长上下文窗口分钟级构建智能客服系统](https://aws.amazon.com/cn/blogs/china/fast-fashion-e-commerce-agent-design-ideas-and-application-practice-part-one/)
- [2. 借助 LangChain/LangGraph 和 MCP 重塑行业的智能化生态系统](https://aws.amazon.com/cn/blogs/china/fast-fashion-e-commerce-agent-design-ideas-and-application-practice-part-two/)
- [3. 借助 Transcribe/Polly 打造新一代智能语音客服，实现媲美人工客服的对话体验](https://aws.amazon.com/cn/blogs/china/fast-fashion-e-commerce-agent-design-ideas-and-application-practice-part-three/)
- [4. 借助Amazon AgentCore 实现智能客服 SOP 的可执行 MCP 工具化实践](https://aws.amazon.com/cn/blogs/china/intelligent-agent-design-approach-and-application-practice-in-the-fast-fashion-e-commerce-industry-4/)
- [6. 借助 Amazon Bedrock AgentCore MCP Server，Amazon Bedrock，Strands Agents，Kiro 实现智能体极速研发](https://aws.amazon.com/cn/blogs/china/design-and-practical-application-of-intelligent-agents-in-e-commerce-industry/)
- [7. Amazon Bedrock AgentCore Runtime 深度解析和场景分析](https://aws.amazon.com/cn/blogs/china/amazon-bedrock-agentcore-runtime-deep-dive-and-scenario-analysis/)
- [8. 基于 WebSocket 的语音系统：Nova 2 Sonic, AgentCore, Strands Agents 企业级架构实践](https://aws.amazon.com/cn/blogs/china/fast-fashion-ecommerce-agent-design-8-websocket-voice-system/)
- [基于Strands Agents SDK和Amazon Bedrock AgentCore构建商品详情图广告词审查Agent](https://aws.amazon.com/cn/blogs/china/product-ad-review-agent-with-strands-sdk-bedrock/)
### E-Commerce 选品和设计
- [依托 Amazon Bedrock AgentCore 紫讯打造浏览器自动化智能体 BrowserAct](https://www.amazonaws.cn/en/customer-stories/zixuntech-browseract/)
- [阿尔特携手 Amazon AgentCore ，打造懂你的AI，智能搜索成本降低34%](https://aws.amazon.com/cn/blogs/china/arte-partners-with-amazon-agentcore/)
- [垂直电商以图搜图再升级：DINO 模型带来精准匹配体验](https://aws.amazon.com/cn/blogs/china/vertical-e-commerce-image-search-upgraded-dino-model-brings-accurate-matching-experience/)
- [图片侵权检测](https://eric-bot.com/)
### Amazon Global Selling
- [Amazon SP API MCP](https://github.com/amzn/selling-partner-api-samples/blob/main/use-cases/sp-api-dev-mcp)

### 导购和客服
- [How Amazon is using generative and agentic AI to transform the shopping experience](https://www.aboutamazon.com/news/retail/amazon-agentic-ai-gen-ai-shopping)  
  - [Amazon’s next-gen AI assistant Rufus for shopping is now even smarter, more capable, and more helpful](https://www.aboutamazon.com/news/retail/amazon-rufus-ai-assistant-personalized-shopping-features)
  - [How Rufus scales conversational shopping experiences to millions of Amazon customers](https://aws.amazon.com/blogs/machine-learning/how-rufus-scales-conversational-shopping-experiences-to-millions-of-amazon-customers-with-amazon-bedrock/)
  - [Amazon’s new AI-powered shopping feature ‘Help Me Decide’ makes it easy to quickly pick the right product](https://www.aboutamazon.com/news/retail/amazon-things-to-buy-help-me-decide-gen-ai)
  - [Introducing Amazon Lens Live: Instant scanning, real-time product matches, and insights from Amazon's AI Shopping Assistant](https://www.aboutamazon.com/news/retail/search-image-amazon-lens-live-shopping-rufus)
  - [Introducing seven new features of the Agentic Shopping Assistant on AWS](https://aws.amazon.com/blogs/industries/introducing-seven-new-features-of-the-agentic-shopping-assistant-on-aws/)
  - [EBD - intelligent recommendation practice](https://aws.amazon.com/cn/blogs/china/recommendation-eyebuydirect-ai-intelligent-practice/)
- [Visa Intelligent Commerce on AWS: Enabling agentic commerce with Amazon Bedrock AgentCore](https://aws.amazon.com/blogs/machine-learning/introducing-visa-intelligent-commerce-on-aws-enabling-agentic-commerce-with-amazon-bedrock-agentcore/)
- [零售退换货 Agent · POC 架构与运行解析](rch/refund-exchange-demo.html) - 退换货售后智能体 POC：架构、AWS Context 本体与 Glue 数据湖订单表、退款风险判断与运行过程演示

### GEO 生成式引擎优化
- [GEO 运营方案总结](rch/GEO-summary.md) - 让品牌在 ChatGPT / Claude / Gemini / Perplexity 等 AI 回答中被准确理解、可信引用、适时推荐：品牌档案 / 知识资产 / 行为日志三类运营基础，问题集规划 → 可见性扫描 → 营销内容生成 → 持续监控 → 效果归因 → 策略校准六步闭环，以及基于 CloudFront、ECS Fargate、Bedrock AgentCore、Step Functions 的 AWS 技术架构

### 物流和供应链
- [物流数据湖构建与分析中台转型案例分析](https://aws.amazon.com/cn/blogs/china/logistics-data-lake-construction-and-analytics-middle-office-transformation-case-study/)
- [Amazon Location Service Proxy - 实时地图本土语言跟随, 多区域ALS 支持，地图瓦片拖拽交互](https://github.com/aws-samples/sample-api-proxy-for-multi-region-location-service)
  
## FSI
### Banking & Online Banking
- [Claude for Financial Services 中文全解](https://mp.weixin.qq.com/s/w-4hoSO-j0Uy_uw2KcwkEw)
- [Agentic Fraud Detection on AWS](https://catalog.us-east-1.prod.workshops.aws/workshops/027b661c-4083-431d-8357-147bee42e867/en-US)
### Quant Trading
- [Aeron – the global technology standard for high-throughput, low-latency, fault-tolerant trading systems](https://aeron.io/)
  - [standby Cluster improved availability, disaster recovery, and load management](https://aeron.io/premium-docs/aeron-cluster-standby/standby-overview.html)
- [Agentic Backtesting for Quants by Bedrock AgentCore and Strands Agents](https://catalog.us-east-1.prod.workshops.aws/workshops/dcf31eb4-6479-48ed-acc5-e58fe1f53656/en-US)
	- [backtrader - A feature-rich Python framework for backtesting and trading](https://www.backtrader.com/)
	- 
- [量化学堂]
  - [Day 26 因子拥挤：为什么"好用的招式"用多了就失效](fsi/06_Quant-factor-crowding.md) - 因子拥挤的定义与发现期 / 扩散期 / 拥挤期三阶段、2007 年 8 月"量化海啸"与 2024 年 A 股小盘股流动性危机、量化机构的应对；技术方案：流式实时拥挤度计算、因子 IC 衰减监控、策略相关性分析；客户场景：九坤投资的"因子工厂"
  - [Day 153 LLM 与量化的"化学反应"](fsi/07_Quant-llm-quant-agent-fusion.md) - LLM 进入量化的三个阶段（查询工具 → Alpha 挖掘加速器 → 自主研究员 Agent）、三大坑（幻觉、过拟合、成本）、Two Sigma 公开案例与客户沟通点、中国量化机构 LLM 落地现状；客户场景：宽德投资的 AI 实验室
### Payment
- [支付行业基础知识](fsi/payment_industry_fundamentals.pptx) - 从商业模式和收入驱动理解支付行业：行业分类、八大业务领域、一笔卡支付经过的机构、六阶段交易生命周期、行业趋势
- [Agents that transact: Introducing Amazon Bedrock AgentCore payments, built with Coinbase and Stripe](https://aws.amazon.com/blogs/machine-learning/agents-that-transact-introducing-amazon-bedrock-agentcore-payments-built-with-coinbase-and-stripe/)
  - [基于Amazon Bedrock AgentCore与 x402 的Agentic Payment 方案](https://aws.amazon.com/cn/blogs/china/ai-agent-based-on-amazon-bedrock-agentcore-x402-agentic-payment-solution/)
- [Zero-ETL 在支付业务离线数据上的实践](https://aws.amazon.com/cn/blogs/china/zero-etl-practice-on-offline-payment-business-data/)
### Insurance
- [Documents to Decisions: Agentic Underwriting with Amazon Bedrock event](https://catalog.workshops.aws/workshops/0eb7cf8e-2946-4be3-a1b8-5c6d82037ba3/en-US)
	- [The complete source code for this workshop](https://github.com/aws-samples/sample-genai-underwriting-workbench-demo)

### FinTech Executive Workshop
2026-11-13 金融科技高管研讨会各 Session 的要点回顾（PDF）：
- [AI 重塑全球金融科技：资本流向、财富管理创新与综合金融服务的下一阶段](fsi/01_FinTech_AI_Trends.pdf)
- [AI 时代的网络安全新范式：从边界防御走向持续验证、最小授权与智能体治理](security/ai_security/02_AI_Cybersecurity.pdf)
- [链上金融的机构化进程：稳定币、代币化存款、资产代币化与下一代金融基础设施](fsi/03_Onchain_Finance.pdf)
- [东南亚银行技术现代化：核心系统重构、采购决策与金融科技供应商的竞争定位](fsi/04_SEA_Banking_Modernization.pdf)
- [金融科技出海与 AI 产品化：Airwallex、金融一账通的市场进入、组织建设与业务演进](fsi/05_Airwallex_OneConnect_Roundtable.pdf)

## Hospitality
- [travel concierge agent](https://github.com/awslabs/amazon-bedrock-agentcore-samples/tree/main/05-blueprints/travel-concierge-agent)
- [基于AgentCore构建自学习、可进化的文旅行业近似信息抽取Agents](https://aws.amazon.com/cn/blogs/china/self-learning-evolvable-agents-for-cultural-tourism-info-extraction-with-agentcore/)
- [PKFARE Introduces AI Customer Service Agent to Simplify Post-Ticketing Automation in Flight Distribution](https://aws.amazon.com/cn/blogs/china/pkfare-ai-agent-simplifies-post-ticketing-automation-flight-distribution/)