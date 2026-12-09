# VPC Connectivity: Cross Account

使用 VPC 技术实现跨账号网络互联（Direct Connect / SD-WAN / VPN 仅简单提及，不展开）。

## Docs

- [VPC-Cross-Account-Connection](VPC-Cross-Account-Connection.md)：跨账号互联三种方案：VPC Peering、VPC Endpoint Service（PrivateLink）、Transit Gateway，附方向、前置条件、吞吐、集成和成本对比表
- [VPC_Lattice](VPC_Lattice.md)：Amazon VPC Lattice 是什么（服务、服务网络、IAM 鉴权，跨 VPC 和账号用服务名互相调用）、与 Peering、TGW、PrivateLink、ALB、服务网格的区别，以及 AgentCore Gateway 通过 resource gateway 连接私有端点时为什么需要它（托管与自管两种模式对比）
