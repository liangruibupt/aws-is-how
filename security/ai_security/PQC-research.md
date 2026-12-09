# 后量子密码（PQC）研究：监管时间表、AWS 服务就绪状态与行业共识

信息截至 2026-12-09。主要依据三份材料：[AWS 迁移指南](https://aws.amazon.com/security/post-quantum-cryptography/migrating-to-post-quantum-cryptography/)、[AWS PQ 就绪页](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)、[Anthropic 转载的联合声明](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography)；并补充核对了 [NIST IR 8547 终版](https://csrc.nist.gov/pubs/ir/8547/final)和 [CISA 联合声明](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities)。

标注说明：**[页面]** 来自 AWS 页面原文；**[NIST]** 来自 NIST IR 8547 终版原文；**[归纳]** 是我的整理与判断，不是来源原话。AWS 页面是持续更新的，服务状态以抓取当天为准。

## 1. 结论先行

1. **机密性风险今天就存在，认证与签名风险要等量子计算机出现。** 攻击者可以现在录下加密流量，等量子计算机成熟后再解密（harvest now, decrypt later，HNDL）。NIST 把它列为迁移紧迫的主要原因之一 **[NIST]**。所以传输加密（TLS、VPN、数据库连接）和长保密期数据最先迁移。
2. **时间表集中在 2030 年前后，2035 年收尾。** NIST 在 2030 年后弃用、2035 年后禁用 RSA、ECDSA、EdDSA 和 (EC)DH；美国联邦高价值系统的密钥建立要在 2030-12-31 前完成，数字签名在 2031-12-31 前完成 **[NIST]**。欧盟、英国、加拿大等也以 2030 / 2031 / 2035 为节点（见第 3 节）。
3. **AWS 已把大部分服务端点升级为混合 PQ 密钥交换，但需要客户动手的部分不少。** 该页约 100 项服务中，70 项的控制面端点已发布混合密钥交换，客户只需升级客户端；ALB / NLB、API Gateway、Site-to-Site VPN、Transfer Family、Aurora / RDS / DocumentDB 的数据库连接需要客户主动启用；Classic Load Balancer 明确没有 PQC 计划 **[页面]**。
4. **可观测性落后于功能。** 页面中 76 行写着 CloudTrail 目前只记录 TLS 版本和密码套件，key exchange 字段"即将提供"；只有 13 行已经能通过 `tlsDetails` 看到 key exchange **[页面]**。要证明"我的流量确实走了 ML-KEM"，现在并不总是做得到。
5. **行业信号是"时间表被压缩"，不是"密码已被攻破"。** 2026-12-02，Amazon、Anthropic、Apple、Cloudflare、Google、Meta、Microsoft、OpenAI、Oracle 联合声明支持美国政府的迁移要求；同日 CISA 等机构评估"近期的超级智能进展不构成即时、广泛的威胁"，同时要求产业和政府加快升级 **[CISA]**。

## 2. 背景：威胁、标准与算法

### 2.1 两类威胁，节奏不同

| 类型 | 影响什么 | 何时有风险 | 优先级 |
|---|---|---|---|
| HNDL（先存后解） | 保密性：TLS、VPN、数据库连接、加密备份 | 今天录包，量子计算机出现后解密 | 高，先做 |
| 签名与认证被伪造 | 证书、代码签名、令牌、审批签名 | 量子计算机出现之后才能实时伪造 | 随后做，但 PKI 提前期长 |
| 对称算法与哈希 | AES-256、SHA-2/3 | 量子时代仍可用（需足够的密钥长度） | 通常无需迁移 |

**[归纳]**：该分类也是 NIST 与各国时间表背后的逻辑。长保密期的数据最先迁移，这一点 NIST 原文明确写到 **[NIST]**。

### 2.2 NIST 标准与算法

| 用途 | 标准算法 | 说明 |
|---|---|---|
| 密钥建立 | **ML-KEM**（FIPS 203，源自 CRYSTALS-Kyber） | 目前唯一获批的 PQ 密钥建立方案；NIST 建议默认用 ML-KEM-768，需要更高强度时用 ML-KEM-1024；HQC 已被选为备选，其 FIPS 仍在制定中 **[NIST]** |
| 数字签名 | **ML-DSA**（FIPS 204）、**SLH-DSA**（FIPS 205） | 前者基于格，后者基于哈希 **[NIST]** |
| 有状态哈希签名 | LMS / HSS、XMSS / XMSS^MT（SP 800-208） | 适合固件签名等特定场景 **[NIST]** |

FIPS 203 / 204 / 205 于 2024 年 8 月发布 **[页面]**，详见 [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final)、[FIPS 204](https://csrc.nist.gov/pubs/fips/204/final)、[FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)。

### 2.3 NIST IR 8547：弃用与禁用时间

AWS 页面引用的是 NIST IR 8547 的初稿（IPD）。该文件已在 **2026 年 10 月发布终版**，其中的 2030 / 2035 节点与 AWS 页面转述的一致 **[NIST]**：

- 所有量子易受攻击的公钥密码（RSA、ECDSA、EdDSA、DH、MQV、ECDH 等）：**2030 年后弃用，2035 年后禁用**。
- 联邦高价值资产和高影响系统（依据 EO 14412、OMB M-26-15）：**密钥建立 2030-12-31 前、数字签名 2031-12-31 前**完成 PQC 迁移，期限早于通用的 2030–2035 窗口。
- 联邦机构须在 2030-01-02 前支持 TLS 1.3（EO 14306 与 OMB M-26-15）。
- NSM-10 设定的 2035 年联邦整体迁移目标不变。

### 2.4 混合方案是否必选

NIST 的立场是中性的：混合方案（经典算法 + PQC）可以对冲新算法的实现缺陷，也可以满足仍要求经典算法的行业规定；但会增加复杂度，通常只是过渡手段，之后还会有第二次迁移 **[NIST]**。德国 BSI、法国 ANSSI 则明确推荐混合方案 **[页面]**。AWS 当前各服务采用的都是混合 PQ 密钥交换（经典密钥交换加 ML-KEM，TLS 中常见的组合是 X25519MLKEM768）。

## 3. 监管时间表（来自 AWS 迁移指南）

AWS 页面按地区和行业摘录了各监管机构的要求，并提醒各组织以自己所在的监管机构要求为准。下表整理其中的时间节点：

| 地区 / 行业 | 机构与文件 | 关键节点 |
|---|---|---|
| 美国 | NIST FIPS 203/204/205；IR 8547 | 2030 后弃用，2035 后禁用；联邦高价值系统更早，见 2.3 |
| 欧盟 | European Commission 协调实施路线图建议 | 高风险系统（数据需保密 10 年）2030 年前；其余 2035 年前 |
| 英国 | NCSC 量子安全密码白皮书 | 2028 年前完成密码资产发现；2031 年前迁移高优先级系统；2035 年前全部完成 |
| 德国 | BSI TR-02102 | 所有部署推荐混合 PQC；高风险系统 2030 年前；2031 年后不再使用传统密码 |
| 法国 | ANSSI 立场文件 | 推荐混合；处理敏感数据的产品 2027 年起用抗量子算法；市场上所有产品 2030 年起 |
| 澳大利亚 | ASD 规划指南 | 2030 年前完成迁移，不再使用传统非对称算法；2030 年后建议更强参数（如 ML-KEM-1024） |
| 加拿大 | ITSM.40.001 | 2026 年 4 月前提交初始迁移计划并每年汇报；高优先级系统（尤其是公网上易受 HNDL 的系统）2031 年底前；其余 2035 年底前 |
| 阿联酋 | National Encryption Policy v1.0 | 政府实体盘点所有公钥密码系统、制定过渡计划、先在实验室测试再上生产、建立抗量子产品的采购政策 |
| 金融 | G7 Cyber Expert Group 路线图；ASC X9 | 关键金融系统 2034 年前完成；X9 给出密码资产盘点、基于风险的排序、迁移计划、密码敏捷性的指导 |
| 电信 | GSMA 后量子电信网络工作组 | 无强制期限，提供风险评估方法与 5G / 6G 场景的最佳实践 |

按年份看节点：

| 年份 | 节点 |
|---|---|
| 2027 | 法国：处理敏感数据的产品使用抗量子算法 |
| 2028 | 英国：完成密码资产发现 |
| 2030 | 欧盟与德国高风险系统；澳大利亚完成迁移；法国全部产品；NIST 弃用；美国联邦高价值系统的密钥建立（12-31） |
| 2031 | 英国与加拿大高优先级系统；德国不再使用传统密码；美国联邦高价值系统的签名（12-31） |
| 2034 | G7 CEG：关键金融系统 |
| 2035 | 欧盟其余系统、英国、加拿大全部完成；NIST 禁用 |

**[归纳]**：最早的硬节点是 2027 年（法国）和 2028 年（英国盘点）。盘点是所有监管文件的第一步，而且不依赖任何产品或标准，现在就可以开始。

## 4. 行业联合声明与背景

### 4.1 声明内容

Anthropic 页面转载的声明由 Amazon、Anthropic、Apple、Cloudflare、Google、Meta、Microsoft、OpenAI、Oracle 共同署名。大意是：这些公司强烈支持美国政府的指导意见，即组织应迁移到 NIST PQC 标准的算法并尽快加速迁移；同时表示正在帮助组织和政府在互联网上落实这项变化。页面本身没有写日期，媒体报道的发布时间为 2026-12-02（周三）（见 [Al Jazeera](https://www.aljazeera.com/economy/2026/12/3/tech-giants-urge-shift-to-post-quantum-encryption-after-us-govt-warning)、[dig.watch](https://dig.watch/updates/big-tech-joint-statement-post-quantum-cryptography)）。

署名方的数量有出入：Anthropic 页面列了九家（含 Meta），当时的多数媒体报道写的是八家、不含 Meta。可能是后来补入，我没有核实，引用时以 Anthropic 页面为准并注明。

### 4.2 触发背景

- **NSA 要求加速：** 同日，NSA 呼吁政府网络运营者"立即"加快采用后量子加密（据 Al Jazeera 报道，未核对 NSA 原文）。
- **CISA / ONCD / NSA 联合声明：** 指出新一代前沿 AI 模型已经能解决一些此前未解的数学难题，这对密码系统有"实质影响"；当前评估是这些进展"不构成即时、广泛的威胁"，但政府和产业应尽快升级数字基础设施。声明还提到，EO 14412《Securing the Nation Against Advanced Cryptographic Attacks》于 6 月签署，用于加快向后量子就绪状态过渡 **[CISA]**。

**[归纳]**：这一组信号把后量子迁移和 AI 能力联系在了一起，所以放在 `ai_security` 目录下是合适的。结论应当平衡：时间表被压缩，但官方并没有说现有密码已被攻破。

## 5. AWS 服务的 PQ 就绪状态

### 5.1 页面范围

该页的标题是 *Support for Post-Quantum Confidentiality*，只覆盖**机密性（ML-KEM 混合密钥交换）**，不覆盖数字签名和 PKI。每个服务有四列：ML-KEM 支持状态、责任划分（透明 / 需客户启用）、可观测性与治理、补充说明。页面抓取于 2026-12-09。

### 5.2 状态分类

| 类别 | 含义 | 服务（页面所列，非完整） |
|---|---|---|
| **透明：更新客户端即可** | 控制面或公共端点已发布混合 PQ 密钥交换，客户无需改配置，但客户端需支持 | 控制面端点共 70 项，例如 Auto Scaling、CloudFormation、CodeDeploy、SQS、SNS、ElastiCache、AppSync、Cloud Map；另有 KMS、Secrets Manager、STS、IAM、IAM Identity Center、IAM Roles Anywhere、S3、ACM、Private CA、Payment Cryptography、CodeBuild、CodePipeline、Network Firewall、Firewall Manager、DynamoDB 等 |
| **默认启用** | 无需客户操作 | CloudFront：客户端到边缘节点的连接在所有现有安全策略下默认优先混合 PQ，到源站的连接标注为"即将支持"；Cognito 自定义域的用户池可以使用优先混合 PQ 的 TLS 策略 |
| **需客户启用（opt-in）** | 客户要改 TLS 策略、升级引擎版本或调整配置 | API Gateway（REST API 选 TLS 策略）；ALB / NLB（监听器应用 PQ 策略）；Site-to-Site VPN（IKEv2，增加一轮密钥交换，允许 ML-KEM 512 / 768 / 1024）；Transfer Family SFTP（配置优先 ML-KEM）；Aurora MySQL 8.4.8 以上；Aurora PostgreSQL 18 以上并更新 SSL groups；RDS MySQL 8.4.11 以上、RDS MariaDB 12.3.3 以上、RDS PostgreSQL 18 以上；DocumentDB 数据面 8.0.3 以上 |
| **仅部分覆盖** | 不是所有端点都已支持 | DynamoDB：非 FIPS 端点已发布，DAX 与 FIPS 端点"即将支持"；Direct Connect：API 端点已支持，MACsec 需用更新的客户端配置；CloudHSM：控制面已支持，数据面本来就是客户端到 HSM 的端到端加密通道 |
| **无 PQC 计划** | AWS 明确不做 | **Classic Load Balancer**：建议迁移到 ELB（ALB / NLB） |
| **页面未列出** | 页面里没有这一行，需另行确认 | Bedrock、Lambda、EKS、MSK、OpenSearch、Route 53、WAF、Shield、Systems Manager 等 |

注意"页面未列出"不等于"不支持"，只表示这份页面没有给出状态；需要到各服务文档或 AWS 客户团队确认。

### 5.3 可观测性与治理

| 能力 | 状态 |
|---|---|
| CloudTrail `tlsDetails` | 13 行已提供 TLS 版本、密码套件和 key exchange（如 KMS、S3、STS、ACM、Private CA、Payment Cryptography） |
| CloudTrail 暂不含 key exchange | 76 行写明目前只含 TLS 版本和密码套件，key exchange"即将提供" |
| ALB / NLB | 连接日志 / 访问日志包含 `keyExchange`；IAM 条件键支持允许 PQ 就绪的 SSL 策略、拒绝旧策略 |
| CloudFront | 可以开启返回 TLS 信息（含 key exchange）的响应头，并通过辅助函数写入访问日志 |
| 数据库 | 连接的 TLS 信息可写入数据库日志；PostgreSQL 目前只记录 TLS 版本和密码套件 |
| S3 | 数据面日志含 TLS 版本和密码套件，key exchange"即将提供"；IAM 条件键可强制使用 TLS |
| Secrets Manager | 2026 年 4 月起，缓存客户端（含 Secrets Manager Agent）的当前版本默认启用并优先混合 PQ |

**[归纳]**：落地时最容易遇到的两个问题是：一，opt-in 的服务不会自动生效，Terraform / CloudFormation 里的默认 TLS 策略需要显式改写；二，一部分服务暂时拿不到 key exchange 的审计证据，需要先靠配置证明（TLS 策略、数据库版本、客户端版本），等日志字段上线后再补。

## 6. 迁移方法

以下步骤综合自第 3 节的监管文件和第 5 节的服务状态，属于 **[归纳]**，每一步都标出了对应的出处。

| 步骤 | 做什么 | 依据 |
|---|---|---|
| 1. 盘点 | 建立密码资产清单（CBOM）：每一处公钥密码的位置、算法、用途、所有者、保密寿命 | 英国 2028 年前完成发现；阿联酋要求盘点所有公钥系统；X9 的资产盘点；加拿大的识别阶段 |
| 2. 排序 | 按"数据保密寿命 × 暴露面"排序；公网上传输、保密期长的先做 | 欧盟以 10 年保密期划分高风险；加拿大先迁易受 HNDL 的公网系统；X9 的风险优先 |
| 3. 先保密性、后签名 | 先启用混合 ML-KEM 密钥交换；签名与 PKI 提前期长，另起一条线并行规划 | 页面只覆盖机密性；NIST 联邦期限：密钥建立 2030，签名 2031 |
| 4. 选混合还是纯 PQ | 过渡期优先混合；注意澳大利亚等国对 2030 年后更强参数的要求 | BSI、ANSSI 推荐混合；NIST 视混合为过渡手段；ASD 的 ML-KEM-1024 |
| 5. 密码敏捷性 | 算法、参数、证书链能替换，不写死在代码和镜像里；签名字段、证书大小要留余量 | X9 的敏捷性要求；NIST 指出混合方案后还会有第二次迁移 |
| 6. 验证与审计 | 用日志与配置证明 PQ 生效；用 IAM / SCP 条件防止回退到旧策略 | 第 5.3 节的可观测性与治理能力 |
| 7. 采购与供应链 | 在合同和采购中要求供应商给出 PQC 路线；实验室先测再上线 | 阿联酋的采购政策与实验室测试要求 |

### 6.1 AWS 客户的检查清单

**[归纳]**，对应第 5.2 节：

- [ ] 客户端：SDK、运行时、TLS 库升级到支持混合 ML-KEM 的版本，透明类服务才会真正走 PQ。
- [ ] ALB / NLB：监听器改用 PQ 就绪的 TLS 策略；用 IAM 条件键限制只能创建 PQ 策略的监听器。
- [ ] API Gateway：选择优先混合 PQ 的 TLS 策略。
- [ ] 数据库：升级到页面给出的最低版本（Aurora / RDS MySQL 8.4.x、PostgreSQL 18、MariaDB 12.3.3、DocumentDB 8.0.3），更新客户端与 SSL groups。
- [ ] Site-to-Site VPN：改为 IKEv2，添加密钥交换轮次并允许 ML-KEM 方法。
- [ ] Transfer Family：更新 SFTP 端点配置与客户端。
- [ ] Classic Load Balancer：迁移到 ALB / NLB。
- [ ] 页面未列出的服务（如 Bedrock、MSK、EKS）：向服务团队确认。
- [ ] 审计：用 CloudTrail `tlsDetails`、ALB / NLB 日志中的 `keyExchange` 等证据，记录哪些连接已用 PQ。

## 7. 与 AI 场景的关系

本节为 **[归纳]**，不是来源中的结论。

1. **AI 数据适合被"先存后解"。** 训练与微调数据、向量库、对话日志和提示词（常含个人信息与商业秘密）、模型权重都有较长的保密期，传输时又经过 TLS，符合 HNDL 的特征。
2. **AI 系统多了几类新的 TLS 通道。** 客户端到托管模型端点、Agent 到工具与 MCP 服务器、跨云或跨账号的数据同步。这些通道多数由 SDK 和运行时决定是否走 PQ，需要逐一确认。
3. **签名与供应链。** 模型文件、容器镜像、技能包的签名最终也要迁移到 ML-DSA 等算法；这一线不在 AWS 就绪页的范围里，需要另行查各服务的签名能力。
4. **托管模型服务的状态要单独确认。** AWS 就绪页没有列出 Bedrock，不能据此判断它的端点是否已支持 PQ。

## 8. 本目录配套材料

同目录下有两份围绕数字资产交易所场景的 HTML 一页图，是第 6 节方法的具体应用：

- [交易所后量子密码迁移应对：一页简报](后量子密码PQC%20-%20交易所后量子密码迁移应对-一页简报.html)：全栈分层风险、AWS 与客户的责任划分、分优先级路线图。
- [交易所钱包签名后量子风险与加固：一页图](后量子密码PQC%20-%20交易所钱包签名后量子风险与加固-一页图.html)：Nitro Enclave + KMS + MPC 钱包架构的 9 个密码学触点与攻击链。

我对两份材料做了保密内容检查：没有保密标记、内部链接、AWS 账号 ID / ARN，也没有具体客户或交易所名称，引用的都是公开来源。本文没有复核其中的所有日期与产品状态，有两处需要留意：

- 简报写"MSK / 缓存层：PQ 状态文档未明确"。AWS 就绪页其实列了 ElastiCache，不过只有控制面端点；MSK 则没有列出。
- 简报的验收标准里出现 "Readiness Scanner 无 Tier 3"，我在 AWS 就绪页里没有找到这个工具或分级，发布前请核对出处。

## 9. 局限与待确认

- AWS 就绪页是持续更新的，本文的统计（70 项、76 行、13 行）以 2026-12-09 的抓取为准。
- 监管时间表来自 AWS 页面的摘要，实际合规要求以各监管机构的原文为准。
- 该页只涉及机密性，签名（ML-DSA）和 PKI 的状态要看各服务的单独公告。
- NSA 的"立即加速"一句只见于媒体报道，未核对 NSA 原文；联合声明发布日期来自媒体，CISA 页面本身没有日期。
- Meta 是否为联合声明的原始署名方，未核实（见 4.1）。

## 10. 参考资料

- [Migration to Post-Quantum Cryptography - AWS](https://aws.amazon.com/security/post-quantum-cryptography/migrating-to-post-quantum-cryptography/)
- [Support for Post-Quantum Confidentiality - AWS](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)
- [Joint statement on transition to post-quantum cryptography - Anthropic](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography)
- [NIST IR 8547：Transition to Post-Quantum Cryptography Standards（终版，2026-10）](https://csrc.nist.gov/pubs/ir/8547/final)，[PDF](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)
- [CISA：Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities)
- [NIST FIPS 203（ML-KEM）](https://csrc.nist.gov/pubs/fips/203/final)、[FIPS 204（ML-DSA）](https://csrc.nist.gov/pubs/fips/204/final)、[FIPS 205（SLH-DSA）](https://csrc.nist.gov/pubs/fips/205/final)
- 媒体报道：[Al Jazeera](https://www.aljazeera.com/economy/2026/12/3/tech-giants-urge-shift-to-post-quantum-encryption-after-us-govt-warning)、[dig.watch](https://dig.watch/updates/big-tech-joint-statement-post-quantum-cryptography)
- 本仓库已有的相关条目：[AWS post-quantum cryptography migration plan](https://aws.amazon.com/blogs/security/aws-post-quantum-cryptography-migration-plan/)
