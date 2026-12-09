# VPC Lattice 

## VPC Lattice 是什么？

**Amazon VPC Lattice** 是 AWS 的托管式应用网络服务，2023 年 GA。它让不同 VPC、不同账号里的服务能用服务名直接互相调用，你不用自己打通底层网络（VPC Peering、Transit Gateway、路由表、处理 CIDR 重叠），也不用自己维护负载均衡和服务发现。

**它解决的问题**

微服务分散在多个 VPC 和账号里时，传统做法是先把网络连通，再在每个服务前面放 ALB/NLB，再配安全组和 IAM。VPC Lattice 把这些合并成一层：服务之间只要知道对方的服务名，就能按策略访问。

**核心概念**

| 概念 | 是什么 |
|---|---|
| Service（服务） | 一个可被调用的应用，有自己的 DNS 名。后端可以是 EC2、ECS、EKS Pod、Lambda、IP 或 ALB |
| Target group（目标组） | 服务背后实际处理请求的那组资源 |
| Listener / Rule | 按协议、端口、路径、Header 把请求路由到不同目标组，可以按权重分流，用于蓝绿发布、灰度 |
| Service network（服务网络） | 把一批服务和一批 VPC 关联在一起的逻辑边界。关联进来的 VPC 里的客户端可以访问网络里的服务 |
| Auth policy | 基于 IAM 的访问策略，可以设在服务网络上，也可以设在单个服务上，控制谁能调用哪个服务 |
| Resource（资源，2024 年底新增） | 除了 HTTP 服务，还能共享 TCP 资源，例如 RDS 数据库或某个 IP 和端口 |

**特点**
- **跨 VPC、跨账号**：用 AWS RAM 共享服务网络，VPC 之间不用路由互通，CIDR 重叠也没关系。
- **自带负载均衡和健康检查**：支持 HTTP/1.1、HTTP/2、gRPC、HTTPS 和 TLS 透传。
- **零信任访问控制**：用 IAM 和 SigV4 签名做服务到服务的身份认证，可以精确到哪个角色能调用哪个服务的哪个路径。
- **可观测性**：访问日志可以发到 CloudWatch、S3 或 Firehose，还有 CloudWatch 指标。
- **不用 sidecar**：和 Istio、App Mesh 这类服务网格不同，不需要在每个 Pod 里注入代理。EKS 上可以用 AWS Gateway API Controller 管理。

**和其他方案的区别**

| 方案 | 层级 | 适合 |
|---|---|---|
| VPC Peering / Transit Gateway | 网络层（L3），把 VPC 网络打通 | 需要整段网络互通 |
| PrivateLink | 单个服务对外暴露，单向消费 | 把一个服务开放给其他 VPC 或账号 |
| ALB / NLB | 单个 VPC 内的负载均衡 | 单 VPC 应用 |
| **VPC Lattice** | 应用层（L7）服务网络，多对多 | 多 VPC、多账号的微服务互相调用，并统一做访问控制 |
| 服务网格（Istio 等） | L7，基于 sidecar | 需要细粒度流量治理，愿意自己运维 |

**计费**：按服务的小时数、处理的数据量（GB）和请求数收费。具体单价看 [VPC Lattice 定价页](https://aws.amazon.com/vpc/lattice/pricing/)。

**典型场景**
- 平台团队搭一个服务网络，各业务账号把自己的服务挂进来，用 IAM 策略统一管谁能调谁。
- EC2 上的老系统和 EKS、Lambda 上的新服务互相调用，迁移期间按权重逐步切流量。
- 共享一个 RDS 数据库给其他账号的应用访问，不用打通整个 VPC。

详细文档见 [Amazon VPC Lattice 用户指南](https://docs.aws.amazon.com/vpc-lattice/latest/ug/what-is-vpc-lattice.html)。上面的定价结构和功能清单是按我已知的信息写的，没有在这次对话里重新核对官网。

## 为什么 AWS AgentCore Gateway 需要用到它？
AgentCore Gateway 要连 VPC 里的私有资源时，才用到 VPC Lattice。如果你的 MCP Server 或 API 有公网地址，Gateway 直接走公网调用就行，用不上它。

**为什么需要它**

AgentCore Gateway 是 AWS 托管的服务，跑在 AWS 自己的服务账号里，不在你的 VPC 里。你的私有 MCP Server、内部 REST API、私有 API Gateway，或者内网的身份提供方（IdP），都放在你的私有子网里，没有公网地址。

这样就有个问题：托管服务要怎么安全地进到你的 VPC 里？可选的做法有几种：

- 把服务暴露到公网。合规上通常不允许。
- 让 AWS 的服务账号和你的 VPC 做 Peering 或接 Transit Gateway。不现实，CIDR 也可能冲突。
- PrivateLink。方向反了：它是你去访问别人的服务，而这里是 AWS 的服务要进到你的 VPC 里。

VPC Lattice 的 **resource gateway** 正好解决这个问题。它就是你 VPC 子网里的一个网络入口（本质是 ENI），AgentCore 的流量从这里进入你的 VPC，再访问指定的私有 IP 或域名。全程不经过公网，也不用打通两边的网络。

**涉及的 Lattice 组件**（来自 [AgentCore 官方文档](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/vpc-egress-private-endpoints.html)）

| 组件 | 作用 | 谁创建 |
|---|---|---|
| Resource gateway | 你 VPC 子网里的流量入口，绑定子网和安全组 | 托管模式由 AgentCore 创建，自管模式由你创建 |
| Resource configuration | 指向一个具体的私有端点（IP 或 DNS 名），定义 AgentCore 能访问什么 | 同上 |
| Service network resource association | 把上面的 resource configuration 接入 AgentCore 自己的服务网络，AgentCore 才能调用到 | 都由 AgentCore 创建 |

**两种模式**

| | 托管模式（Managed） | 自管模式（Self-managed） |
|---|---|---|
| 你要做的 | 只提供 VPC、子网、安全组 | 自己创建 resource gateway 和 resource configuration |
| 需要 Lattice 的 IAM 权限或改 SCP | 不需要 | 需要 |
| 跨账号 | 不支持，要靠已有的 Peering 或 TGW 架构 | 支持，用 AWS RAM 直接共享，不用 Peering 或 TGW |
| 可见性 | 你的账号里只有一个只读的 ENI | 能看到并审计每条连接，可以单独撤销 |
| Lattice 费用 | 只收数据处理费（按 GB） | 每个资源按小时收费，另加数据处理费 |

**哪些地方会用到**
- **Gateway target**：MCP Server 和 OpenAPI 两类 target 可以配置私有端点（`privateEndpoint`）。
- **AgentCore Identity**：连接 VPC 内部的 OAuth 2.0 身份提供方，入站的 JWT 校验和出站的凭证获取都适用。
- 2026 年 11 月起，托管模式也能用在网络账号共享出来的子网里，适合 hub-and-spoke 加集中防火墙检查的架构（见 [AWS 博客](https://aws.amazon.com/blogs/machine-learning/connect-amazon-bedrock-agentcore-gateway-to-private-apis-in-a-hub-and-spoke-network-with-centralized-inspection/)）。

**和 AgentCore Runtime 的 VPC 模式的区别**

两者方向相反。Runtime 的 VPC 模式是让 agent 本身跑进你的 VPC，由 agent 自己去访问内网资源。Gateway 加 Lattice 是 agent 留在托管环境里，由 Gateway 通过 Lattice 进到你的 VPC 去调用工具。两种可以单独用，也可以一起用（见 [网络架构选型博客](https://aws.amazon.com/blogs/networking-and-content-delivery/choosing-the-right-network-architecture-for-amazon-bedrock-agentcore/)）。