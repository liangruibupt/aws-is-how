# Agent Sandbox Options

## 一、选型漏斗：按功能从上到下过滤

**Code Interpreter → AgentCore Runtime → Lambda MicroVMs → Nitro Sandbox → EKS / E2B → 原生 Firecracker**

越往下，环境和生命周期的控制权越多，团队接手的调度、存储、网络与运维工作也越多。漏斗用于选择代码执行或应用托管方案；AgentCore Runtime 托管应用、Code Interpreter 执行工具代码，两者可以组合。


<table data-id="yf9n6MkTFP" data-col-sizes="211,458,532">
  <tr data-id="jPvZhHhHUv">
    <th data-id="AkBRp0qqJe">层级</th>
    <th data-id="OLj3lZgr22">这一层能解决什么</th>
    <th data-id="Dt20mkAwf9">什么需求推动继续往下</th>
  </tr>
  <tr data-id="LclKEbtS_p" data-row-size="72">
    <td data-id="Ky_mB3nxtZ"><strong>1. Code Interpreter</strong></td>
    <td data-id="uGC8wHc9z9">调用 Python / JavaScript / TypeScript、shell 和文件操作；同 session 保留执行状态</td>
    <td data-id="ejSep_XUhr">预配置环境或2vCPU/8GB、10GB磁盘不足，需要自定义镜像或更大资源</td>
  </tr>
  <tr data-id="tr6CXMq8Tx">
    <td data-id="RFydwWYHkI"><strong>2. AgentCore Runtime</strong></td>
    <td data-id="yWpZBc_bZk">托管自定义 Agent / 工具服务，提供 session 路由；按需组合 Gateway、Memory、Identity、Policy 和观测</td>
    <td data-id="98C2azQ5qa">需要自己控制工作空间的 launch / suspend / resume，而非使用 Runtime 的应用与 session 契约</td>
  </tr>
  <tr data-id="gorYUMmwgw">
    <td data-id="AoazGWtyGf"><strong>3. Lambda MicroVMs</strong></td>
    <td data-id="i7vL-fMN8U">AWS 管节点；团队通过 API 管理 microVM、镜像、内存与磁盘挂起恢复</td>
    <td data-id="jwL8nNlkU_">需要超过8h的VM生命周期、不同设备/架构、自己的装箱与节点策略，或目标Region没有服务入口</td>
  </tr>
  <tr data-id="lHlIaL2qHkUF3JP2VPUJa">
    <td data-id="gHol3NPcnlIi8XOSKoh9G">4<strong>. Nitro Sandbox</strong></td>
    <td data-id="mK0TMKSX_Okw7xV-Zzr8u">AWS用Nitro提供per-Pod VM隔离（独立Guest内核和内存），团队仍运营EKS/ECS集群，无需metal或嵌套虚拟化。<strong>现状</strong>：us-west-2、EKS 1.36 Auto Mode、m7i/m8i；中国区未确认</td>
    <td data-id="UMs5tQiZ9R29CgWMafwmN">需要预览/GA范围外的Region或节点模式（如中国区、托管节点组），新建Pod冷启动要比~30s快且不能靠warm pool，密度超过5 Pod/vCPU，单沙箱DNS 100 qps上限不够，需要内存snapshot/fork，或要自定义沙箱API与模板</td>
  </tr>
  <tr data-id="El53KeH1jS" data-row-size="72">
    <td data-id="3GcKU6Q8SM">5<strong>. EKS / E2B 自建平台</strong></td>
    <td data-id="kqj-dcm7Ad">接管基础设施，复用现成编排、沙箱API、模板和SDK</td>
    <td data-id="gtSC4A1eFg">现有平台的生命周期、网络、存储或调度模型仍不满足要求，团队要自己实现控制面</td>
  </tr>
  <tr data-id="JOUYg19Llz">
    <td data-id="UFQQNGGuIF">6<strong>. 原生 Firecracker</strong></td>
    <td data-id="qs0vM5kQwL">直接使用VMM API、KVM和snapshot原语，构建专用CPU microVM平台</td>
    <td data-id="SCZQukDGMV">到达底层；GPU直通等设备需求应转用QEMU / CLH，而不是继续压向Firecracker</td>
  </tr>
</table>

**先在当前层寻找分支，再降层。** 例如GPU、多日session或x86环境先看 AgentCore Runtime Instances；只有其托管模型不满足要求，才进入EKS自建。已有EKS的团队也可以直接从第4层或第5层开始。

落到第5层后再做两次选择：

1. **平台**：Kubernetes声明式工作负载选agent-sandbox；统一沙箱API和Docker/Kubernetes后端选OpenSandbox；模板化Firecracker工作空间选E2B runtime。
2. **隔离机制**：可信代码可用runc；普通EC2上的用户态内核隔离选gVisor；需要独立Guest Linux选Kata；EKS/ECS的托管VM隔离路径看Nitro Sandboxes。
3. **节点形态**:Kata-FC / E2B / 原生 FC 需要 KVM。嵌套虚拟化 EC2(c8i/m8i/r8i)在每 vCPU ≤ 约 8 个沙箱、或沙箱内存较大时与 metal 无实质差异;高密度轻量沙箱、网络/IO 敏感负载选 metal。见 3.7。

#### 基于功能的决策落点见下表：


<table data-id="88Po_G5HIz" data-col-sizes="511,687">
  <tr data-id="aDCUT22Skx">
    <th data-id="sUjmmrR5SG">功能与团队现状</th>
    <th data-id="QK1gYrj1lZ">直接选择</th>
  </tr>
  <tr data-id="0lNUCXwdIb">
    <td data-id="C-jd62HKPw">预配置代码工具足够</td>
    <td data-id="-5xnDuDFzN">Code Interpreter</td>
  </tr>
  <tr data-id="hQDyzN0itV">
    <td data-id="VR_RUS0PaS">发布自定义Agent / MCP工具服务，使用托管session</td>
    <td data-id="FBX-V1gg29">AgentCore Runtime；多日/GPU/x86走Instances</td>
  </tr>
  <tr data-id="fiX7KC6gfw">
    <td data-id="V18zFRUrpS">显式控制工作空间内存与磁盘挂起恢复，不运营节点</td>
    <td data-id="sP1ADz97NO">Lambda MicroVMs</td>
  </tr>
  <tr data-id="u22fweY1gF">
    <td data-id="Or10U0OIgZ">已有EKS/ECS，需要per-Pod硬件隔离，不想自管Kata/VMM</td>
    <td data-id="9E201CRVm0">Nitro Sandboxes GA；中国区未确认）</td>
  </tr>
  <tr data-id="HhTDn9Y4aQ">
    <td data-id="2ISB187j1B">已有EKS，复用声明式平台</td>
    <td data-id="CXs2XvBCVF">agent-sandbox；应用需要统一沙箱API则选OpenSandbox</td>
  </tr>
  <tr data-id="_x1nhbOaEl">
    <td data-id="9a4Zm9RfD3">自托管Coding工作空间，需要模板、snapshot和SDK执行接口</td>
    <td data-id="yciLRky7MY">E2B runtime + metal</td>
  </tr>
  <tr data-id="Mh9sNt47fT">
    <td data-id="Ca0Ori6dXD">完整Guest内核、GPU直通或机密计算</td>
    <td data-id="PBWtpcbaY9">自建层的Kata；GPU/CC先选QEMU支持路径</td>
  </tr>
  <tr data-id="7eWEEUG-9G">
    <td data-id="xevFyFg-yF">GPU应用、无需Guest内核</td>
    <td data-id="yt9gjbnXYi">gVisor nvproxy，使用支持的NVIDIA驱动</td>
  </tr>
  <tr data-id="7ic9fcdeB6">
    <td data-id="5KZalgUANp">普通EC2上运行不可信用户代码，不需要Guest内核</td>
    <td data-id="r2hh_8IDpN">gVisor systrap</td>
  </tr>
  <tr data-id="A4mQbkOdi-">
    <td data-id="CGChd8rFv1">需要自定义平台的调度、网络与snapshot实现</td>
    <td data-id="EtCg-UDMsr">原生Firecracker；设备需求超出FC时转QEMU / CLH</td>
  </tr>
</table>

**从最高的可用层开始，功能满足就停；同层按API、状态、设备和现有运维体系作取舍。**

## 二、托管层：Code Interpreter、AgentCore、Lambda MicroVMs

### 2.1 Code Interpreter：先复用代码执行工具

AgentCore Code Interpreter提供预配置的Python、JavaScript和TypeScript环境，支持代码、shell、AWS CLI和文件操作。每个session运行在独立microVM中，同session的多次执行保留变量、文件和环境状态。


<table data-id="xeyEf7Gpbo" data-col-sizes="140,644">
  <tr data-id="7pkQ7Z4Axk">
    <th data-id="IblgnayWy2">项目</th>
    <th data-id="SsTMJGL1_G">能力</th>
  </tr>
  <tr data-id="F-aBLSUUGz">
    <td data-id="7yrg8AOoRY">Session</td>
    <td data-id="z7DEqFgCmV">默认15分钟，创建时可配置到8h；开发者显式启动/停止</td>
  </tr>
  <tr data-id="-uxDI7W0Uy">
    <td data-id="_nD0Xa59Sf">资源上限</td>
    <td data-id="IcFTJh9Jmh">每session最高2vCPU/8GB，磁盘10GB；不可提高</td>
  </tr>
  <tr data-id="XQ3db7Xt5G">
    <td data-id="ATua8uibQ1">执行</td>
    <td data-id="FaK_sVZz26">同步请求最长15分钟；异步命令最长8h</td>
  </tr>
  <tr data-id="2oR1Sz9bQu">
    <td data-id="gWg-64wchK">文件</td>
    <td data-id="6UwiaMi3lK">inline上传最高100MB；通过S3/terminal处理最高5GB文件；可配置文件系统</td>
  </tr>
  <tr data-id="zVtCw8FPFT">
    <td data-id="USOT0PvZrC">网络与权限</td>
    <td data-id="fOoNejofdb">网络模式、VPC连接、execution role；CloudTrail和CloudWatch</td>
  </tr>
  <tr data-id="FkDw7jwIYw">
    <td data-id="35BzmBpYnb">费用</td>
    <td data-id="lzaNKT8VH5">按实际CPU和内存资源消耗逐秒收费</td>
  </tr>
</table>

**选择它**：Agent主要做数据分析、计算、生成文件，预配置语言环境已经够用。团队只集成工具调用，不再自建沙箱API和运行节点。

**转到Runtime**：需要发布自己的服务、镜像和依赖栈，或把整个Agent应用放进托管执行环境。超过2vCPU/8GB则先选Runtime Instances或Lambda MVM；Code Interpreter仍可作为应用调用的工具。

来源：[工具概览](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/code-interpreter-tool.html)、[资源与session](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/code-interpreter-resource-session-management.html)、[session配置](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/code-interpreter-session-characteristics.html)、[资源/执行配额](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/bedrock-agentcore-limits.html#code-interpreter-service-limits)。

### 2.2 AgentCore Runtime：托管自定义应用

Runtime部署容器镜像或代码包，托管Agent与MCP/A2A工具服务，并按session路由请求。session内可执行shell、连接交互终端；团队负责应用、依赖、IAM和网络配置，AWS负责底层计算管理。

AgentCore的其他服务按需组合：

- **Gateway**：把API/Lambda转换成MCP工具，并连接MCP server。
- **有状态MCP**：Runtime支持Elicitation、Sampling、Progress等session交互。
- **Memory**：保存应用记忆；VM内存与进程状态属于运行环境。
- **Identity**：管理身份与工具访问授权。
- **Policy**：Cedar与Dogwood时序策略，通过Gateway控制工具调用。
- **Registry**：注册和发现AI资源。
- **Browser、Observability、Evaluations、Optimization**：浏览器工具、观测、评估和优化。

#### 同层比较：microVMs 与 Instances


<table data-id="64Z8UaFpJR" data-col-sizes="0,248,747">
  <tr data-id="3YuTlMEc0e">
    <th data-id="naqebi3ooQ">维度</th>
    <th data-id="HqMENtrRxl">Runtime microVMs</th>
    <th data-id="PAWpj_BOUI">Runtime Instances</th>
  </tr>
  <tr data-id="oo9OgBfgoA">
    <td data-id="1VFt9LivOO">计算</td>
    <td data-id="Jg0WlVP_yG">Serverless；每session独立microVM</td>
    <td data-id="uRt5c6tgYa">客户账号内AWS托管EC2；每session对应一台独立EC2，同session的多个Agent共享实例资源与文件系统；首次调用含实例启动时间</td>
  </tr>
  <tr data-id="cdRlR3pvPy">
    <td data-id="pLmY5_XfUp">资源</td>
    <td data-id="KhE0_SaBjA">每session最高2vCPU/8GB</td>
    <td data-id="Vhn5TzlWop">Capacity provider选择EC2规格</td>
  </tr>
  <tr data-id="ZS1BAypQIS">
    <td data-id="b2qOu-QQ0b">Session上限</td>
    <td data-id="-RXp4QJRHc">8h</td>
    <td data-id="t-KwHLJQU4">14天</td>
  </tr>
  <tr data-id="ssXlVNeLMs">
    <td data-id="Fo8aHU0RRE">架构</td>
    <td data-id="ILTadcFnaL">arm64</td>
    <td data-id="R_LFz5mnHB">x86_64、arm64</td>
  </tr>
  <tr data-id="hd_7Kix9W8">
    <td data-id="smL6V53Sl0">网络</td>
    <td data-id="vAZPlVa1hN">PUBLIC或VPC</td>
    <td data-id="wlY_MZGcxR">仅VPC</td>
  </tr>
  <tr data-id="zaGx_ohPMV">
    <td data-id="SJMXl8xDRm">Region</td>
    <td data-id="HtxBOwz3F0">全部AgentCore商业Region及GovCloud</td>
    <td data-id="QbFa6pnEVB">us-east-1、us-east-2、us-west-2、eu-central-1、eu-west-1、ap-south-1、ap-southeast-1、ap-southeast-2、ap-northeast-1（8/6 GA）</td>
  </tr>
  <tr data-id="ZYgITpDvNr">
    <td data-id="hbOrYvkAUq">GPU</td>
    <td data-id="8dk3uSqrpe">无</td>
    <td data-id="Q8zqpqGJYa">Capacity provider中指定GPU/加速器实例类型：NVIDIA g4dn、g5、g6、g6e、gr6、g6f、gr6f、g7e，AWS inf2（Inferentia2）；其他加速器族创建时报ValidationException。AgentCore预装驱动，CUDA镜像无需打包驱动；支持CUDA计算与Vulkan/EGL/GLX图形；同实例多Agent共享GPU</td>
  </tr>
  <tr data-id="IsBPFwoDZG">
    <td data-id="I7zoFc6ScE">基础设施配置</td>
    <td data-id="mnA0ZSSady">AWS调度；开发者设置session参数</td>
    <td data-id="mzU0BQStq_">Capacity provider选择实例；AWS管理启动、补丁和扩缩容</td>
  </tr>
  <tr data-id="AnfnkhEZLx">
    <td data-id="nh3VomdagP">文件</td>
    <td data-id="YVhJh5sjz4">managed session storage或BYO文件系统</td>
    <td data-id="RGPnbBZVGr">持久EBS</td>
  </tr>
  <tr data-id="wCOhI91_h-">
    <td data-id="iBcVMysfXd">费用</td>
    <td data-id="wdGXA1WQ0S">实际CPU/内存消耗</td>
    <td data-id="9Ae7s_RtDg">EC2费用+管理费；CPU实例示例为OD价的12%</td>
  </tr>
  <tr data-id="qeNWr0kH3z">
    <td data-id="-3qupJwv2F">优先用途</td>
    <td data-id="5P0945ib0l">I/O-heavy、短周期和突发Agent</td>
    <td data-id="SfzU-yaT3z">多日、GPU、较大规格或特定EC2硬件的Agent</td>
  </tr>
</table>

**短周期serverless应用选microVMs；多日session、GPU或x86工作负载选Instances。** Instances停止后保留EBS文件；保留运行进程则保持实例运行。

#### 同层比较：Runtime V1 与 V2


<table data-id="nXmBTebvK3" data-col-sizes="0,246,642">
  <tr data-id="sMkc91lgBQ">
    <th data-id="TmiIKd_uYU">维度</th>
    <th data-id="0-49j76loe">V1</th>
    <th data-id="3Pvtg2z05v">V2</th>
  </tr>
  <tr data-id="iPmD6MvrDy">
    <td data-id="AXh0AzWN4w">启动</td>
    <td data-id="mIhtO8MgL5">初始化执行环境</td>
    <td data-id="qFzq0oWKjb">恢复预初始化snapshot</td>
  </tr>
  <tr data-id="b4wgcfO0am">
    <td data-id="wLUxAkFfFb">发布</td>
    <td data-id="i429GrdgSN">常规创建/更新</td>
    <td data-id="18MLfjby8G">创建/更新需数分钟准备snapshot；首次健康<code>/ping</code>触发快照，初始化限120秒</td>
  </tr>
  <tr data-id="GBnvBRfRuL">
    <td data-id="699dIgYLma">按需CPU价</td>
    <td data-id="XjdM6ChSVF">USD0.0895/vCPU-h</td>
    <td data-id="OK0EsqO1AW">USD0.1276/vCPU-h</td>
  </tr>
  <tr data-id="1IhlqKjhU0">
    <td data-id="VeK6MSMj3g">按需内存价</td>
    <td data-id="8hmPuL-uoQ">USD0.00945/GB-h</td>
    <td data-id="_9Tx5q3MiH">USD0.0169/GB-h</td>
  </tr>
  <tr data-id="2tzCPePu7S">
    <td data-id="JL9omvKXQM">默认与Region</td>
    <td data-id="y4udfGs_xR">默认平台版本</td>
    <td data-id="Jit8tH5Utx">us-east-1、us-east-2、us-west-2、eu-west-1、ap-northeast-1</td>
  </tr>
</table>

费率来自官方Pricing页面。V2随应用释放回收内存，闲置内存120秒后自动回收；Runtime最低内存计费128MB。**大镜像、突发并发和可释放内存的应用优先V2；固定内存、稳定负载要同时看V1的较低单价。** V2的优势来自snapshot启动与内存回收，不是单价更低。预初始化snapshot用于新session启动，持久文件使用文件系统服务。

Runtime默认active session workloads配额：us-east-1/us-west-2为5,000，其他Region为2,500，可申请提高；新session创建默认25 TPS。

managed session storage为公开预览，单session最高1GB，14天idle expiry，版本更新重置；预览期间不收使用费。BYO EFS/S3 Files通过VPC配置接入。Runtime、Code Interpreter和Browser均可连接客户VPC；serverless计算由服务侧托管，Instances的EC2则位于客户账号。

来源：[Runtime](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/agents-tools-runtime.html)、[Instances](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-instances-how-it-works.html)、[V2](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-how-it-works.html)、[Shell](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-shell-execution.html)、[Pricing](https://aws.amazon.com/bedrock/agentcore/pricing/)、[配额](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/bedrock-agentcore-limits.html)、[Supported Regions](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/agentcore-regions.html)。

### 2.3 Lambda MicroVMs：托管数据平面，自己做沙箱控制平面

Lambda MicroVMs提供独立Guest Linux、内存和磁盘；Dockerfile构建MicroVM Image，开发者显式创建、挂起、恢复、终止VM。AWS运营底层节点，团队构建工作空间API、调度、授权、状态与工具集成。


<table data-id="nWEE2JnMrg" data-col-sizes="182,753">
  <tr data-id="HZE7vXawOq">
    <th data-id="_oisDDmiQL">项目</th>
    <th data-id="FJfsdjp5-E">能力</th>
  </tr>
  <tr data-id="nLwYD207GC">
    <td data-id="CSbhKaDVCG">生命周期</td>
    <td data-id="KIAASYS66g">内存+磁盘snapshot；总生命周期28,800秒（8h），包含运行与挂起</td>
  </tr>
  <tr data-id="5QJMURxQc3">
    <td data-id="kvG3G-0azZ">资源</td>
    <td data-id="e26hp0ofME">最高16vCPU / 32GB；baseline与最高4倍burst；arm64，CPU-only</td>
  </tr>
  <tr data-id="p_MTG1p3jD">
    <td data-id="6nhVXlcBLQ">网络</td>
    <td data-id="eNQmPncao2">独立HTTPS endpoint；HTTP/2、gRPC、WebSocket及私网连接</td>
  </tr>
  <tr data-id="XlDbOgQmpK">
    <td data-id="oCX75UBZUj">认证</td>
    <td data-id="kKnwW-0txY">管理API与执行角色用IAM；endpoint用按端口授权、有期限的JWE token</td>
  </tr>
  <tr data-id="qAwKGXWLxr">
    <td data-id="imm5RQuEmV">MCP</td>
    <td data-id="P8Zr0bnGe6">在Guest内运行标准MCP server；工具发现、授权和路由由上层平台提供</td>
  </tr>
  <tr data-id="GkOslD-Pjk">
    <td data-id="GC3pF0hsQa">默认API速率</td>
    <td data-id="opx5QF3o20">RunMicrovm、ResumeMicrovm持续/突发均5 TPS，可提高</td>
  </tr>
  <tr data-id="TW9CwufA_I">
    <td data-id="XpqcK9h1BN">连接与吞吐</td>
    <td data-id="e3rTmM2-yV">1vCPU为8连接，16vCPU为128连接；4vCPU/8GB为40 RPS，16vCPU/32GB为160 RPS</td>
  </tr>
  <tr data-id="1vhKg6cKve">
    <td data-id="qOY0MHPyA3">计费</td>
    <td data-id="y3jI3hcpCd">running baseline、实际额外burst、snapshot读写/存储与数据传输</td>
  </tr>
</table>

**选择它**：需要自己定义工作空间生命周期，尤其是显式保存和恢复内存/进程，但不想运营节点fleet。

**进入自建层**：生命周期要超过8h，或需要GPU、x86等不同环境；若需求仍是应用托管，先回看Runtime Instances。

#### 10% CPU busy 与burst计费

以1vCPU/2GiB baseline、忙碌时1vCPU、90%时间等LLM为例：

- **Running等待LLM**：仍收1c/2G baseline。
- **超过baseline**：只对额外CPU/内存的实际使用时长收费。当前峰值1c，额外burst为0。
- **Suspended**：停止compute费；挂起写snapshot、恢复读snapshot，保存收storage费。镜像snapshot还有一周最低保留期。

AgentCore按实际CPU消耗收费，Lambda MVM按running baseline收费，二者不是同一种用量表。把LLM等待改成挂起，需要处理未完成请求，并计入新增snapshot周期。

来源：[生命周期](https://docs.aws.amazon.com/lambda/latest/dg/microvms-launching.html)、[配额](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html#microvms-quotas)、[Pricing及示例](https://aws.amazon.com/lambda/pricing/)。

## 三、自建平台层：EKS 与 E2B

### 3.1 同层比较：先选控制面

三种方案都由团队运营基础设施，差别是复用哪套工作空间API和编排模型。


<table data-id="mKxnCoZ5Kk" data-col-sizes="0,279,327,395">
  <tr data-id="pTdFe-PMJS">
    <th data-id="EI5T4KILGe">维度</th>
    <th data-id="lIzt09sray">EKS + Agent-Sandbox</th>
    <th data-id="6tRI4d_m9M">OpenSandbox</th>
    <th data-id="Yidz5Fl2N8">E2B Runtime + EC2 metal</th>
  </tr>
  <tr data-id="LbAIy6IJ8I">
    <td data-id="r0Xq9tkySU">核心接口</td>
    <td data-id="gQd-sAa5G7">Kubernetes CRD / Controller</td>
    <td data-id="JRezm9ir_k">沙箱生命周期与执行API、多语言SDK、CLI/MCP</td>
    <td data-id="phJpbYjQqD">沙箱REST API、SDK、模板与envd进程/文件接口</td>
  </tr>
  <tr data-id="B-SDrBDJf5">
    <td data-id="NpG0LXqj4u">编排入口</td>
    <td data-id="EsNS2bGgAn">Sandbox、Template、Claim、WarmPool</td>
    <td data-id="2yprK9txoH">Docker或Kubernetes后端；可接Fast Sandbox</td>
    <td data-id="mUvDVX9F6_">Placement、节点Orchestrator；节点发现支持Nomad/Kubernetes/static</td>
  </tr>
  <tr data-id="0Mk9K-bn0c">
    <td data-id="c6L29_fAd2">工作空间</td>
    <td data-id="xi979MtJ_5">Kubernetes Pod</td>
    <td data-id="fAd22qeKjr">命令、文件、代码、浏览器/桌面工作环境</td>
    <td data-id="Pw1N7hBk9F">Firecracker Linux microVM</td>
  </tr>
  <tr data-id="oAykT_6Unl">
    <td data-id="K56LAx5Uif">隔离选择</td>
    <td data-id="4-OLPu7vas">RuntimeClass选择runc/gVisor/Kata等</td>
    <td data-id="bPI_U-hADJ">由所选后端/runtime提供</td>
    <td data-id="hQ-m5z3wf-">Firecracker</td>
  </tr>
  <tr data-id="1TEeiHOtPv">
    <td data-id="M7JXn4XGJ0">状态路径</td>
    <td data-id="ilCywIEiZv">v1.0.5挂起保留PVC，恢复重建Pod</td>
    <td data-id="yC15JP96KZ">后端分流；Fast Sandbox checkpoint保存rootfs、VM状态和内存</td>
    <td data-id="ZvspxExAgW">模板/snapshot恢复；文件、内存与VM状态由runtime管理</td>
  </tr>
  <tr data-id="rrQgY77eGW">
    <td data-id="695Cgw22VR">主要自管组件</td>
    <td data-id="Fv-bsJTR6c">EKS、Controller、runtime、节点、网络/存储</td>
    <td data-id="s22INy8XPH">API server、后端控制面、runtime、节点、网络/存储</td>
    <td data-id="ud39jN5hiJ">API/Placement、Orchestrator、代理、模板构建、数据库、snapshot及metal fleet</td>
  </tr>
  <tr data-id="lufmqQhaWp">
    <td data-id="BZSnspJY1E">优先选择理由</td>
    <td data-id="AaYeSn8n9c">复用既有Kubernetes平台、GitOps、网络与存储体系</td>
    <td data-id="6g06QRDx25">应用需要统一沙箱API，并在Docker/Kubernetes间复用</td>
    <td data-id="OHh-OQM9vf">Coding Agent需要现成模板、文件/进程API和Firecracker snapshot工作空间</td>
  </tr>
</table>

**已有成熟EKS，先选Agent-Sandbox或OpenSandbox；以Firecracker工作空间API为核心，先选E2B runtime。** E2B也可发现Kubernetes节点，差别不只是“Nomad还是Kubernetes”，而是团队准备采用的沙箱控制面与工作空间契约。

### 3.2 Agent-sandbox 与 OpenSandbox

Agent-sandbox属于Kubernetes SIG Apps，负责隔离、有状态、单实例工作负载的声明式管理；runtime负责执行边界。

**Agent-sandbox v1.0.5：**


<table data-id="TseC8FPI_S" data-col-sizes="143,704">
  <tr data-id="E0lHYIJrcr">
    <th data-id="rXm_8QGhus">能力</th>
    <th data-id="e6SUEH6gV_">实现</th>
  </tr>
  <tr data-id="E5tgCS0LOy">
    <td data-id="bUO59apKeQ">生命周期</td>
    <td data-id="g6vISmi-Y7">Sandbox、SandboxTemplate、SandboxClaim、SandboxWarmPool</td>
  </tr>
  <tr data-id="Aa_tlh0iLP">
    <td data-id="BHQWq1xxVE">WarmPool</td>
    <td data-id="w3cT8x-uqR">预先运行空白Sandbox，Claim领取；预热期间占容量</td>
  </tr>
  <tr data-id="2x43TP4xHO">
    <td data-id="rw5bJAvXq1">文件持久化</td>
    <td data-id="5lRscL5xse">PVC跨Pod重建保留文件</td>
  </tr>
  <tr data-id="n2G8IybBSm">
    <td data-id="meawPS-tas">挂起/恢复</td>
    <td data-id="HsOf0vVs2u"><code>operatingMode: Suspended</code>删除backing Pod；恢复重建Pod，不保留进程内存</td>
  </tr>
  <tr data-id="pTdma5rUCK">
    <td data-id="AD37zTtwLV">网络策略</td>
    <td data-id="lwWSohWOwV">Template Managed允许Sandbox Router入口和公网出口，限制内部/元数据访问；由CNI执行</td>
  </tr>
  <tr data-id="JgICwYEubV">
    <td data-id="22eswwx5Ow">网络身份</td>
    <td data-id="HE_0XFOmTm"><code>service: true</code>创建Headless Service，提供稳定名称</td>
  </tr>
  <tr data-id="7-FAwPGlTA">
    <td data-id="zVdWrYn5-3">观测</td>
    <td data-id="aZf_cRLs96">OpenTelemetry/Tracing；gVisor可接Falco</td>
  </tr>
</table>

自动空闲挂起、网络请求触发恢复仍在该版本roadmap。Agent协作通过API、消息或共享存储实现。

**OpenSandbox**提供统一沙箱API及Docker/Kubernetes后端，覆盖命令、文件、代码、浏览器和桌面集成。当前上游Fast Sandbox路径支持Firecracker checkpoint：保存rootfs、VM/device/vCPU状态和Guest内存，完成写入后释放Fastlet容量；恢复可调度到另一Fastlet，客户端重新解析endpoint。它与普通operator后端使用不同的checkpoint机制。

来源：[agent-sandbox v1.0.5](https://github.com/kubernetes-sigs/agent-sandbox/tree/v1.0.5)、[API](https://github.com/kubernetes-sigs/agent-sandbox/blob/v1.0.5/api/v1beta1/sandbox_types.go)、[roadmap](https://github.com/kubernetes-sigs/agent-sandbox/blob/v1.0.5/roadmap.md)、[OpenSandbox](https://github.com/alibaba/OpenSandbox)、[Fast Sandbox checkpoint](https://github.com/alibaba/OpenSandbox/blob/main/docs/architecture/fast-sandbox/checkpoints.md)。

### 3.3 E2B runtime + EC2 metal

E2B开源后端包含API/Placement、节点Orchestrator、模板构建、连接代理和VM内envd。API决定VM放在哪个节点，Orchestrator负责Firecracker、网络和存储，envd提供进程/文件操作。

创建工作空间是恢复预启动模板：内存按page fault惰性加载，rootfs使用copy-on-write；filesystem-only模板则从磁盘启动。模板和snapshot存放对象存储，运行状态与路由使用数据库/缓存。

团队负责metal容量、扩缩容、AZ分布、排水与补丁，以及控制面、网络、镜像、snapshot保存/恢复/清理。暂停vCPU只停止执行；完成snapshot并回收VM资源才能释放内存，EC2费用则要等fleet缩减才下降。

**选E2B的价值是复用整套工作空间后端，不是只复用Firecracker。** runtime提供placement、模板、连接和SDK执行接口，原生FC只提供VMM原语。

来源：[runtime](https://github.com/e2b-dev/runtime)、[架构](https://github.com/e2b-dev/runtime/blob/main/docs/ARCHITECTURE.md)。

### 3.4 同层比较：runc、gVisor与Kata

这里比较的是Kubernetes容器执行路径，不是与托管平台打分。


<table data-id="DdD3DAooQ3" data-col-sizes="0,368,348,388">
  <tr data-id="Y5xvTeklvo">
    <th data-id="vIzyyN3XMy">维度</th>
    <th data-id="8ShGoz9I1h">runc</th>
    <th data-id="ItLNZjyPdJ">gVisor / runsc</th>
    <th data-id="1--uotO11C">Kata + VMM</th>
  </tr>
  <tr data-id="7WYnqeBe_m">
    <td data-id="95RnpU4rSc">执行边界</td>
    <td data-id="i1jUZH7D9e">Namespace、cgroup及宿主内核安全机制</td>
    <td data-id="44Z_xYkW5S">Sentry用户态应用内核</td>
    <td data-id="MBsqrny5HX">独立Guest Linux + VM边界</td>
  </tr>
  <tr data-id="JePa-8TeRo">
    <td data-id="s2kDMXZZzF">系统调用</td>
    <td data-id="5QLPvz3JWD">由宿主Linux处理</td>
    <td data-id="rP5eh1_zoM">Sentry实现Linux接口，受限访问宿主</td>
    <td data-id="DOGcHPCRiN">Guest Linux处理；VMM提供虚拟设备</td>
  </tr>
  <tr data-id="pE-V4jdwqw">
    <td data-id="cygxOXJT12">Host虚拟化要求</td>
    <td data-id="CxLl11Jk3N">无</td>
    <td data-id="Co7lCJUCxG">默认systrap无；KVM路径有</td>
    <td data-id="mjp8S2bB2g">KVM/MSHV等，由VMM决定</td>
  </tr>
  <tr data-id="oTeN6mI7vT">
    <td data-id="h_SKYgYstg">内核能力</td>
    <td data-id="FuiR1eOfWN">宿主内核功能</td>
    <td data-id="u9ygSDdeA8">Sentry已实现的接口</td>
    <td data-id="l6-U8aW-DO">Guest内核与虚拟设备功能</td>
  </tr>
  <tr data-id="AwJnyGcLrw">
    <td data-id="GTsYxKt6uf">资源组成</td>
    <td data-id="09J5ZEUjRT">容器进程与runtime</td>
    <td data-id="GWTx7lPrrG">容器进程、Sentry/Gofer</td>
    <td data-id="YkDY61D6Hc">应用、Guest内核、VMM及Guest资源</td>
  </tr>
  <tr data-id="YyDl3r5V0b">
    <td data-id="AJHzj8qvQi">GPU路径</td>
    <td data-id="gj42-UtP2a">宿主驱动/容器工具栈</td>
    <td data-id="dmgg3QNXwU">NVIDIA <code>nvproxy</code>代理</td>
    <td data-id="6f3vpqbGtw">Guest设备直通；Kata GPU主维护路径为QEMU</td>
  </tr>
  <tr data-id="LLXwfZTGeD">
    <td data-id="gQ8PSVFtmK">适用选择</td>
    <td data-id="lhpge9uStS">可信工作负载</td>
    <td data-id="hYPlIU_lAi">不可信用户代码，且无需完整Guest内核</td>
    <td data-id="YiqMCbjjlq">需要硬件VM边界或Guest内核/设备的工作负载</td>
  </tr>
</table>

**实测(m8id,嵌套 EC2 / metal;OCI 直跑与 `ctr run`):**


<table data-col-sizes="202,452,251,233">
  <tr data-id="08-pS19tbN65xL1_oHlUs">
    <th data-id="vBte_mGSPalcPseNfTIUZ"></th>
    <th data-id="-Jb5m7NY6hsYlwOS61c6o">runc</th>
    <th data-id="uWSZ1oIhjhsxk69QgHUgk">gVisor(systrap)</th>
    <th data-id="0IOSDH7n34QU0hYYEj0eQ">Kata-FC</th>
  </tr>
  <tr data-id="9DVaYaLYZYX4QH2JT0X1Z">
    <td data-id="Y9JVpjdwLWa1fwinB4Mvo">启动</td>
    <td data-id="OjaRCibL-A3tkQ_OrWtss">13 / 40 ms(受前一刻负载影响大,只作量级参考)</td>
    <td data-id="TN0LOlmdvRL6MJXyUo5n4">31.5 / 77 ms</td>
    <td data-id="_wZfDHkmq_0qPtuA6f3re">2,026 / 1,766 ms</td>
  </tr>
  <tr data-id="ZzMF1gyJknZHqx3aQMauY">
    <td data-id="vWzzokZtbVRbjqUOgbV0X">每沙箱宿主内存(空载)</td>
    <td data-id="PfHM0bjpJUfnB5lydxIoG">≈ 0–6 MiB</td>
    <td data-id="mBMIu5npBs-s4DEhoT3eC">15 / 37 MiB</td>
    <td data-id="6PBZDzF6cH7zbh-GUxCkK">164 / 166 MiB</td>
  </tr>
  <tr data-id="iZx-PE4vENidmlTVxv_-4">
    <td data-id="lAlRcMrptcY2OrqnIli8M">系统调用(原生约 100 ns)</td>
    <td data-id="AnWwSgkoG8ginG3iy7-x_">100 ns</td>
    <td data-id="7YCq_jMowPWRETXryx3e1"><strong>7.8 / 3.8 µs</strong>(慢 38–78 倍)</td>
    <td data-id="r6szNRMGXnlbVFpBzSH1y">63 ns(Guest 内核)</td>
  </tr>
  <tr data-id="INrJO4pEI7VX-jvSvTxzt">
    <td data-id="O5yDoINfa5RQkumNdxAIx">计算 / 内存访问</td>
    <td data-id="8MSWVsxoBJkGi_5dCW0cP">与宿主相同</td>
    <td data-id="cKeodclQi4msOSTCMR9T6">与宿主相同(≤ 1%)</td>
    <td data-id="NCQpXeyc7BrD4jQglk8Ox">≤ 2%</td>
  </tr>
  <tr data-id="jWgOp-377NT2LeuT62GPG">
    <td data-id="or8A4ORHN-9RryYIO2yQS">受嵌套 VM 数量上限约束</td>
    <td data-id="S4E_8ykVwgHzMWaZxgT6i">否</td>
    <td data-id="hynlsIejPKTXA_iPY295-"><strong>否</strong>(不用 KVM)</td>
    <td data-id="26q2IZeX0HLmLMVkytmnM">是</td>
  </tr>
</table>

gVisor 的代价集中在系统调用(大量小文件 IO、进程创建、`npm install` 类负载明显变慢),但内存约为 Kata 的 1/10,且不受嵌套上限约束。

​

**不可信代码不要只靠runc共享宿主内核。** gVisor把Linux接口处理移到Sentry；Kata把执行移到独立Guest。需要内核模块、Guest内核行为或设备直通时选Kata；普通EC2、避免嵌套虚拟化的用户空间工作负载选gVisor。

gVisor默认systrap，通过seccomp进行系统调用拦截；KVM是另一种platform。Sentry、文件系统和网络处理都有资源开销。它支持checkpoint/restore和Falco，平台负责checkpoint保存、恢复与路由。

GPU使用`--nvproxy`，代理指定NVIDIA驱动的ioctl；支持模型包括T4、A100、A10G、L4、H100。支持驱动列表可用`runsc nvproxy list-supported-drivers`读取。GPU硬件隔离仍由NVIDIA设备/驱动配置提供，nvproxy不新增硬件分区，也不验证DMA buffers。

来源：[gVisor安全架构](https://gvisor.dev/docs/architecture_guide/intro/)、[兼容性](https://gvisor.dev/docs/user_guide/compatibility/)、[GPU](https://github.com/google/gvisor/blob/master/g3doc/user_guide/gpu.md)、[checkpoint](https://gvisor.dev/docs/user_guide/checkpoint_restore/)、[Kata VMM](https://github.com/kata-containers/kata-containers/blob/main/docs/hypervisors.md)。

### 3.5 同层比较：Kata的QEMU、CLH、Firecracker

**设备、GPU和机密计算走QEMU；现代云Guest、virtio-fs和资源热调整看CLH；精简CPU microVM及snapshot工作空间看Firecracker。** Kata官方把QEMU列为GPU与机密计算支持最完善的路径。

下表列上游VMM能力，Kata集成选择见上段。Firecracker设备功能绑定v1.17.0。


<table data-id="zb4yYmoi0U" data-col-sizes="0,361,336,398">
  <tr data-id="u9c58J4eHQ">
    <th data-id="p9Ff33uVce">能力</th>
    <th data-id="gpdSqhHB08">QEMU</th>
    <th data-id="_-NIOsBOIC">Cloud Hypervisor</th>
    <th data-id="xAvMIPtuPO">Firecracker v1.17.0</th>
  </tr>
  <tr data-id="hElJuW9zeM">
    <td data-id="frhyok9Iq-">CPU hotplug</td>
    <td data-id="_p5swLP4Ae">支持，如x86 PC</td>
    <td data-id="6LwwokwWHy">支持；SNP模式关闭</td>
    <td data-id="-zlk8lwgMi">启动时固定vCPU配置</td>
  </tr>
  <tr data-id="0ve_sA-Iav">
    <td data-id="QS8MWDUoG-">Memory hotplug</td>
    <td data-id="c9hXAzwanY">支持，如pc-dimm</td>
    <td data-id="OfiGzWjc4n">支持virtio-mem/resize SNP模式关闭</td>
    <td data-id="bUIBlBmQAn">支持virtio-mem</td>
  </tr>
  <tr data-id="jx-UPFO6xO">
    <td data-id="kuva4xBf8d">PCI/device hotplug</td>
    <td data-id="uHAshZmcZi">支持，如ACPI PCI hotplug</td>
    <td data-id="Hza97dYbKm">支持VFIO和virtio设备</td>
    <td data-id="WZU_E1EwLf">virtio-block/pmem/net，Developer Preview</td>
  </tr>
  <tr data-id="5mHQnfSDIC">
    <td data-id="k-ok4sZ4Rn">virtio-fs</td>
    <td data-id="vHOAVyf_rQ">vhost-user-fs</td>
    <td data-id="KUurkxYcVJ">vhost-user-fs</td>
    <td data-id="Zi2Va8VTRz">无</td>
  </tr>
  <tr data-id="FO16fGJ_Pi">
    <td data-id="ZxUSYThuGx">virtio-blk</td>
    <td data-id="34nF7ngkyD">支持</td>
    <td data-id="hNa5s0Tv9h">支持</td>
    <td data-id="E6fN6yQsgz">支持 后端为文件/块设备</td>
  </tr>
  <tr data-id="tpdnCbTyoh">
    <td data-id="bvGJYkSBNh">vhost-user</td>
    <td data-id="zwezEkoqUY">支持</td>
    <td data-id="7Lu0Ej_A8R">blk/fs/net及通用设备</td>
    <td data-id="AJgIIZ0h9w">vhost-user-block，Developer Preview</td>
  </tr>
  <tr data-id="tYrCqU5hAq">
    <td data-id="EGevUZSg6r">VFIO / GPU直通</td>
    <td data-id="SDQBZMtzFT">支持；Kata GPU主维护路径</td>
    <td data-id="amlwzFG32T">支持VFIO、NVIDIA GPU与GPUDirect P2P</td>
    <td data-id="WXNwQtQheM">无</td>
  </tr>
  <tr data-id="RK4SY4qe-Q">
    <td data-id="gkS1q5S06B">UEFI</td>
    <td data-id="GiYMPc1_Nt">OVMF等固件</td>
    <td data-id="E5dWV0LRDk">edk2固件</td>
    <td data-id="D-dMxQIeCK">direct Linux kernel boot</td>
  </tr>
  <tr data-id="bQCrn-8X00">
    <td data-id="XHUi26dHGz">Windows Guest</td>
    <td data-id="SowUr9ifYF">支持</td>
    <td data-id="huUHizehOY">Windows 10 / Server 2019</td>
    <td data-id="I7TmiZxa6l">Linux Guest</td>
  </tr>
  <tr data-id="_jUIuiK2pz">
    <td data-id="LSm0WCMfh1">Live migration</td>
    <td data-id="qQ3VwWJfAs">支持；TDX迁移在roadmap</td>
    <td data-id="nTs97Sa1F7">支持；同版本间迁移</td>
    <td data-id="avw5zhcUep">停机snapshot/restore</td>
  </tr>
  <tr data-id="8fLFIOKvU9">
    <td data-id="_Wadz6lBlg">Snapshot / restore</td>
    <td data-id="0roxgBa25h">savevm/loadvm</td>
    <td data-id="1FJsF4bU06">支持；同版本恢复</td>
    <td data-id="lENOuRLYHv">内存与VM状态；磁盘由平台管理</td>
  </tr>
  <tr data-id="yAWJGoK6hV">
    <td data-id="beOeF17x0k">Intel TDX</td>
    <td data-id="i_prVdqt1o">支持TDX Guest</td>
    <td data-id="1kXNRm7Fyp">Experimental</td>
    <td data-id="nZrjpTPPDt">无</td>
  </tr>
  <tr data-id="7ZzvTOsEEq">
    <td data-id="lAVzQ8tP-Y">AMD SEV-SNP</td>
    <td data-id="2DXxvj1Efo">支持SNP Guest</td>
    <td data-id="6_cVECR0z7">支持KVM/MSHV；无CPU/内存热插拔、HugeTLB与vIOMMU</td>
    <td data-id="ZfnOKZFc5Q">无</td>
  </tr>
  <tr data-id="hKxEwPlG5M">
    <td data-id="gXa4i-2Wf_">pmem</td>
    <td data-id="AeXs5j5ai1">virtio-pmem</td>
    <td data-id="8PEpfYehF1">virtio-pmem</td>
    <td data-id="v89O10P3uQ">virtio-pmem</td>
  </tr>
  <tr data-id="auh25NihhI">
    <td data-id="4lxZwyEBpu">架构</td>
    <td data-id="w28yHSwIfY">x86、arm、riscv、s390x、ppc、mips等目标架构</td>
    <td data-id="Eb_4dXXClR">x86_64/aarch64；riscv64为有限功能实验支持</td>
    <td data-id="Iohv487-AB">x86_64/aarch64</td>
  </tr>
  <tr data-id="lN6O6qEZQc">
    <td data-id="QH71bRcIWY">Hypervisor</td>
    <td data-id="gVK-43i5sD">AWS/Linux常用KVM；另有Xen/HVF/WHPX等与TCG仿真</td>
    <td data-id="0iGe8JkZnu">KVM / MSHV</td>
    <td data-id="pSrqKxvshm">KVM</td>
  </tr>
</table>

**实现条件**：FC virtio-mem在启动前配置热插拔池，Guest启用`CONFIG_VIRTIO_MEM`，x86\_64最低Linux 5.16、aarch64最低5.18。FC设备热插拔启用`--enable-pci`，Guest手动rescan，拔除前先释放设备；设备热插拔与vhost-user-block属于Developer Preview。FC的差分快照也为Developer Preview，arm64恢复保持GIC版本一致。Kata当前GPU/TDX/SNP集成集中在QEMU；独立CLH的VFIO/TEE能力列在本表。

**Kata-FC 版本**:Kata 4.x(runtime-rs)已移除 Firecracker,Kata-FC 需固定在 3.x(最后一个为 3.32.0)。 **EKS AL2023 节点**:nodeadm 生成的 containerd 配置没有 `imports` 行(drop-in 不生效),且默认 `discard_unpacked_layers = true`,会让 kata-fc 报 `content digest not found`;需补 imports、关掉该项。有 devmapper 容器后 kubelet `/stats/summary` 返回 500,依赖它的监控在 kata 节点上失效。 **快照与大页**:在嵌套 EC2 上,恢复后的 4K 缺页比 metal 慢 4 倍;用 `huge_pages: "2M"` 建模板、Uffd 恢复可基本抹平(需配套 page-fault handler,官方示例 handler 的 4K 按需模式不可用于生产)。

​

来源：QEMU [CPU hotplug](https://www.qemu.org/docs/master/system/cpu-hotplug.html)、[pc-dimm实现](https://github.com/qemu/qemu/blob/master/hw/mem/pc-dimm.c)、[PCI hotplug](https://github.com/qemu/qemu/blob/master/docs/specs/acpi_pci_hotplug.rst)、[vhost-user](https://www.qemu.org/docs/master/system/devices/virtio/vhost-user.html)、[Monitor/snapshot](https://www.qemu.org/docs/master/system/monitor.html)、[TDX](https://www.qemu.org/docs/master/system/i386/tdx.html)、[AMD加密](https://www.qemu.org/docs/master/system/i386/amd-memory-encryption.html)、[Windows Guest](https://www.qemu.org/docs/master/system/i386/hyperv.html)；CLH [README](https://github.com/cloud-hypervisor/cloud-hypervisor/blob/main/README.md)、[设备模型](https://github.com/cloud-hypervisor/cloud-hypervisor/blob/main/docs/device_model.md)、[VFIO](https://github.com/cloud-hypervisor/cloud-hypervisor/blob/main/docs/vfio.md)、[SNP](https://github.com/cloud-hypervisor/cloud-hypervisor/blob/main/docs/amd_sev_snp.md)；FC v1.17.0 [内存热插拔](https://github.com/firecracker-microvm/firecracker/blob/v1.17.0/docs/memory-hotplug.md)、[设备热插拔](https://github.com/firecracker-microvm/firecracker/blob/v1.17.0/docs/device-hotplug.md)、[vhost-user-block](https://github.com/firecracker-microvm/firecracker/blob/v1.17.0/docs/api_requests/block-vhost-user.md)、[pmem](https://github.com/firecracker-microvm/firecracker/blob/v1.17.0/docs/pmem.md)、[snapshot](https://github.com/firecracker-microvm/firecracker/blob/v1.17.0/docs/snapshotting/snapshot-support.md)。

Firecracker通过virtio-blk把host文件或块设备暴露给Guest；不是EBS专用。每VM独占EBS attachment才会把EC2 attachment数量变成密度限制。共享目录用virtio-fs与远端文件系统承载磁盘镜像，是不同存储路径。

### 3.6 Nitro Sandboxes 与专属Node

两条路径都可避免在普通EC2 VM中嵌套运行自管Guest。


<table data-id="_v_aKMuptr" data-col-sizes="0,455,501">
  <tr data-id="UmOPCuzy2K">
    <th data-id="cubj0WxOjj">维度</th>
    <th data-id="R3c5_xOBqo">Nitro Sandboxes</th>
    <th data-id="HPnICtFc70">1业务Pod / 专属EC2 Node (1Pod 1Node)</th>
  </tr>
  <tr data-id="P-qF8iSsBX">
    <td data-id="KMwq4ZyaAu">隔离单位</td>
    <td data-id="QAdUyHKKbn">per-Pod VM，独立Guest内核和内存</td>
    <td data-id="p_YQAaPf96">整个EC2实例；节点还运行系统DaemonSet</td>
  </tr>
  <tr data-id="6zl3Z8rT3E">
    <td data-id="jKH-Acdb0q">平台入口</td>
    <td data-id="tf7huGsCmP">EKS/ECS；预览EKS用<code>isolated-sandbox</code> RuntimeClass</td>
    <td data-id="VYAgG9aD8C">EKS调度、节点分配与回收</td>
  </tr>
  <tr data-id="zIYOtgzxEN">
    <td data-id="ZiLGjcdzeU">VM管理</td>
    <td data-id="W1c2Znxp3i">Nitro提供底层VM隔离</td>
    <td data-id="325nhf0PQU">直接用EC2实例边界</td>
  </tr>
  <tr data-id="flOEZVtK9h">
    <td data-id="rEK7MHHc2q">状态</td>
    <td data-id="4AUNT-P3Av">预览保存文件后重建；内存checkpoint在roadmap</td>
    <td data-id="fojeHBHmcJ">保持节点运行可保进程；重建依赖持久文件与应用恢复</td>
  </tr>
  <tr data-id="zJaOIgHX-G">
    <td data-id="XbIxmGW0q2">主要代价</td>
    <td data-id="xa9bRScf2P">预览范围、固定Pod开销与启动时间</td>
    <td data-id="TdIHOhTtUJ">每业务Pod占一节点，空闲容量和EC2启动时间</td>
  </tr>
  <tr data-id="NruP8w9N8T">
    <td data-id="mxig8PI3jA">选择</td>
    <td data-id="vO2ZzKneB6">支持范围内需要per-Pod硬件隔离</td>
    <td data-id="6665jBk744">用实例粒度隔离租户，接受较低节点利用率</td>
  </tr>
</table>

Nitro设计基于Nitro System，不需要metal或嵌套虚拟化，机密模式目标包含密码学证明与zero-operator-access，集成目标包括Pod Identity、VPC CNI、EBS/EFS/S3、exec与port-forward。

GA目标为Intel/AMD/Graviton、全部商业区/GovCloud、每vCPU最多5 Pod；中国区未列上线日期。

专属Node上的容器逃逸可能获得节点IAM、kubelet或集群凭据，实例粒度隔离仍要配置最小权限与网络策略。

​

### 3.7 同层比较:节点形态——嵌套虚拟化 EC2 vs EC2 metal(实测)

Kata-FC、E2B runtime 和原生 Firecracker 都需要 `/dev/kvm`:要么用 metal,要么在 c8i/m8i/r8i 上打开嵌套虚拟化。下表是同族机型实测(2026-10,ap-northeast-1): **m8id.8xlarge 开嵌套(32 vCPU,2 台 × 2 轮)vs m8id.metal-48xl(192 vCPU,2 轮)**,两者都是 4 GiB/vCPU、本地 NVMe、gp3 同配置; 沙箱为 Firecracker v1.17 / kata-fc 3.32.0。数字为中位数,括号内为不同实例、不同轮次中位数的范围。


<table data-col-sizes="296,0,0,470">
  <tr data-id="GHKd6rmvd4tGgzovq7MM0">
    <th data-id="yTF59yRu69Svyc8k3gB5i">维度</th>
    <th data-id="xySQ_aGJuYvjjJZBqrCLE">嵌套 EC2(m8id.8xlarge)</th>
    <th data-id="4xjfz4vtgQGTSZzuJRdXG">metal(m8id.metal-48xl)</th>
    <th data-id="F98rUX0r2Nmov5mLt5Ivc">结论</th>
  </tr>
  <tr data-id="gzwabOGy1w42nZ0HPte5f">
    <td data-id="Vf5Z5OI-yQuir80ZZ3hMP">沙箱内计算(整数 / 浮点 / 内存延迟)</td>
    <td data-id="FXjgLq4S_uGPocJaDWWI_">969 / 646 Mops · 110 ns</td>
    <td data-id="Ffq0WfzrR96dHlriNfujW">974 / 649 Mops · 109 ns</td>
    <td data-id="HZS4woaxuDR58mpZP4EQj"><strong>无实质差异</strong>(≤ 2%)</td>
  </tr>
  <tr data-id="J1Kum7PAGADPjlubgdTbV">
    <td data-id="VBI21qz_JpN0DE9P2Ov2Y">单机 microVM 上限(1 vCPU,60 s 后存活)</td>
    <td data-id="9-ED4URPkdHTanziPsiK7"><strong>361</strong>(353–365);背景忙时 <strong>274</strong></td>
    <td data-id="KNIqrqCZqw2nHf2lmQ0Iz">2,400 个全部存活(未到上限)</td>
    <td data-id="z2aNRM8zC2dM5n_1cR6ZG"><strong>嵌套有数量上限</strong>,约每 vCPU 8.5–11 个;超出后 L2 VM-entry 失败、VM 陆续退出</td>
  </tr>
  <tr data-id="CdcAO_XPypsiU98B_gXi7">
    <td data-id="tyxMs-RfBaRHjCrZxrW3E">kata-fc 空载 / 常驻 256 MiB 单机数量</td>
    <td data-id="5WBWRuuw2sIkcZE4Zz_Uh"><strong>276</strong> / 175(后者内存到顶)</td>
    <td data-id="vF6MJ2hbLKIr1wSaTyohc">768 / 512(均未到上限)</td>
    <td data-id="nfRbe0Yp-ZgiIM-BnvDWR">轻量沙箱先撞嵌套上限;有内存负载时两者都先撞内存</td>
  </tr>
  <tr data-id="nFOnh1KZJoHx4wN1w0PzY">
    <td data-id="65qpK3qGCoIxH-2uTa0pA">每沙箱宿主内存(kata-fc 空载 / 常驻 256 MiB)</td>
    <td data-id="zcRZtKJI4AnQBEm1bsz__">164 / 677 MiB</td>
    <td data-id="XkPH8nD3W6eyKDWAXo-NE">166 / 681 MiB</td>
    <td data-id="qOwurhEUg_Ue_AR1hxuaZ"><strong>一样</strong>;按配额(2 GiB)规划会高估约 12 倍</td>
  </tr>
  <tr data-id="b0rKqbnAR_GZbU6-meWtf">
    <td data-id="ap-uA1kYgk4hyNIrXCRH0">kata-fc 冷启动(<code>ctr run</code>)</td>
    <td data-id="6-mbIqfCHCrf0p8wogE02">2,026 ms</td>
    <td data-id="PB9H4JEx0S1rG8uZ9om3b">1,766 ms</td>
    <td data-id="cQbv2Kzop5Q_q39_XjwVP">metal 快 13%;EKS 里用户看到的都是约 2.3 s(kubelet 1 s 状态轮询)</td>
  </tr>
  <tr data-id="jJVHdgSDXhVfazNxkwzef">
    <td data-id="3Dc381Dj2PRCtPsZeZFuo">快照恢复到 guest 可响应(热 / 冷)</td>
    <td data-id="csnheWM2a_syKiLbikOmI">62 / 165 ms</td>
    <td data-id="DlDh8lwHCNjTEn2FNfNcl">54 / 179 ms</td>
    <td data-id="qgprw4QI0cn-Dy4YuAI36">差别不大</td>
  </tr>
  <tr data-id="OQJORZC1CozCcH5mQ0ey9">
    <td data-id="-uO8iH1VHrdbOrUNZkt9F">恢复后读回 512 MiB 工作集(4K 页,热 / 冷)</td>
    <td data-id="6YHYJSPrkgzdLlIhIM9hB">21.9 / 1,321 ms</td>
    <td data-id="4eDwIUrcAYfjsLE_gzI_1">5.0 / 304 ms</td>
    <td data-id="Ha-qn08eJeiTv8W87Scst"><strong>嵌套慢 4 倍</strong>;改用 2M 大页快照(Uffd)后 87 vs 78 ms,基本抹平</td>
  </tr>
  <tr data-id="MNlzWL_xOVvOFeTuyqg7W">
    <td data-id="PJj2ephYHvoBXx6k7I_fX">沙箱内网络:TCP 往返 / 单流</td>
    <td data-id="8JwPJng8qM3yDvDkdF2_I"><strong>93.5 µs / 21 Gbps</strong></td>
    <td data-id="UBHfr8ZwkDW999yrpMiHm">44.7 µs / 37 Gbps</td>
    <td data-id="WTguHzDaoEWLZIbmJ9RpQ"><strong>嵌套损耗主要在这里</strong>(往返 2.1 倍、吞吐 −43%)</td>
  </tr>
  <tr data-id="SFDgDlVHdFvTE2Yb9ZrXH">
    <td data-id="6BqpzVbUsr4qwP91sqsjX">沙箱内 4K 随机写 / 读 IOPS</td>
    <td data-id="KPr0h-zDOTEWuRmke-KQI">18,916 / 7,227</td>
    <td data-id="RJvwB2iS5f7RNlYGaAMvv">50,129 / 8,934</td>
    <td data-id="V9AR3G_de_bMqLli72Cu1">随机写 −62%</td>
  </tr>
  <tr data-id="2S5QmlCqg4jVDVfHIR9c9">
    <td data-id="WXWKHsPrDmF-DA-_M7U9G">背景沙箱忙时的 SLO 拐点(每沙箱 10% vCPU,任务 p99 ≤ 2× 标称)</td>
    <td data-id="Xe5ZL7sJE5I7tb6wjo9FL">CPU 需求 80% 满足、85% 打破</td>
    <td data-id="TC4IFFkCTbEvQIq-VWrkX">95% 仍满足</td>
    <td data-id="-CGtlPdgsQPIrb3iuPsou">嵌套接近饱和时恶化更快,CPU 余量要多留</td>
  </tr>
  <tr data-id="1soXs6hPcy8dRUG6gEX-j">
    <td data-id="zIOPLNQkzfA6JvoXUW7uJ">EKS 单节点 kata-fc pod(两轮)</td>
    <td data-id="Sx_IHA3ahUNhcs2NdHrmZ">267–285</td>
    <td data-id="fcKo51ktBedPk6MOUuD4U">991(被 <code>maxPods=1000</code> 卡住)</td>
    <td data-id="5f4DgMz-nR1dTQW3Rk1nD">EKS 不改变嵌套上限</td>
  </tr>
</table>

**选择**:

- **嵌套 EC2 可用**:每 vCPU ≤ 约 8 个沙箱(按背景忙时的 274/32 留余量),或每沙箱常驻内存较大(几百 MB 以上,先撞内存);负载以计算为主。优点是起步规格小、扩缩粒度细。
- **选 metal**:大量空闲/轻量沙箱的高密度(> 8/vCPU)、网络或磁盘 IO 敏感、频繁冷恢复大工作集,或 CPU 要压到 85% 以上。
- **机型**:轻量沙箱先撞数量上限 → 选最便宜的 c8i;常驻 ≥ 1 GiB 先撞内存 → r8i,此时 r8i.8xlarge 与 r8i.metal-48xl 每沙箱成本几乎相同(Tokyo OD 0.0246 vs 0.0238 $/沙箱·h)。

**部署注意**:

- Karpenter(1.7.x)EC2NodeClass 无 `cpuOptions`,打不开嵌套 → 用 EKS 托管节点组 + 自建启动模板(`CpuOptions.NestedVirtualization=enabled`,实测托管节点组会保留该设置)。
- 嵌套上限在 EKS 里表现为 pod 起不来/运行中退出;pod 事件里的 `failed to setup network for sandbox` 多为 VPC CNI 的临时错误,真正原因看宿主 `dmesg`(VM-entry 失败)与 containerd 日志。
- 默认 `fs.inotify.max_user_instances=128` 会让 kata 单机卡在约 107 个,与形态无关,需调大。
- 突发创建 50 个 pod 需 20–35 s,瓶颈是 VPC CNI(IP 预热、并发建 veth),runc 同样如此,与嵌套无关。

来源:完整测试报告与脚本见 §六 Appendix。

## 四、原生Firecracker：只在现成控制面不够用时继续下沉

原生Firecracker是Rust实现的KVM VMM，不是完整沙箱平台。它直接启动Guest Linux、配置vCPU/内存和虚拟设备，并提供pause、snapshot、restore等API。

**选择原生FC**：团队需要专用的placement、调度、网络、存储、资源回收或snapshot策略，且准备自己实现这些功能。仅仅需要SDK创建Coding工作空间，留在E2B/OpenSandbox层；仅需要声明式管理容器工作负载，留在EKS层。

从原生FC构建平台，需要接上：

- Guest kernel/rootfs构建、模板发布与版本管理。
- jailer/seccomp、cgroup、网络namespace、TAP和IP管理。
- placement、容量扩缩、租户鉴权、代理和文件/进程接口。
- 内存、VM状态与磁盘文件的一致保存、对象存储、缓存和恢复。
- quota、监控、升级、节点故障恢复与snapshot清理。

snapshot保存Guest内存与VM状态，磁盘文件由平台管理。恢复后重建客户端连接；相同snapshot的COW页复用是内存优化，Agent协作使用API/消息/共享存储。

官方性能规格：在指定M5D.metal/M6G.metal、最小Guest配置下，`InstanceStart`至Guest `/sbin/init` ≤125ms；1 CPU/128MiB Guest配置的VMM threads overhead ≤5MiB。它们是VMM/Guest指标，不含工作空间API、网络、卷挂载或应用初始化。

来源：[Firecracker设计](https://github.com/firecracker-microvm/firecracker/blob/main/docs/design.md)、[snapshot](https://github.com/firecracker-microvm/firecracker/blob/main/docs/snapshotting/snapshot-support.md)、[SPECIFICATION](https://github.com/firecracker-microvm/firecracker/blob/main/SPECIFICATION.md)。

## 五、中国区服务情况

**截至2026-10-08。** 全球产品能力见前文；本节记录中国区部署与上线信息。


<table data-id="vQtX6jQbOL" data-col-sizes="308,587,299">
  <tr data-id="x4QKvvM7D-">
    <th data-id="d1JhHhHzUa">方案</th>
    <th data-id="_T7TA42-dn">中国区现状</th>
    <th data-id="_6Vgq_9H-e">来源</th>
  </tr>
  <tr data-id="5FmQEMYD4t">
    <td data-id="qQUjYeQC1y">普通EC2上Kata / VMM嵌套虚拟化</td>
    <td data-id="Vdas_t-iU_">尚不支持；已提PFR，roadmap，预期2027年</td>
    <td data-id="GGkmrhQbX6">Teams 9/14、9/21</td>
  </tr>
  <tr data-id="0_dTBRui66">
    <td data-id="_hUqapke_x">EKS + Kata-FC，metal</td>
    <td data-id="wv3Xpz68Te">Today.AI 9/24起宁夏上线，9/28主要31台C8i metal</td>
    <td data-id="lFby9ccY01">Teams 9/28</td>
  </tr>
  <tr data-id="E47qLEof9v">
    <td data-id="K76Xo5lKcL">专属Node</td>
    <td data-id="3WMBgPdfLN">普通EC2实例粒度隔离，无nested依赖</td>
    <td data-id="4vwB_xX2ic">部署方式</td>
  </tr>
  <tr data-id="L5EQbGrMt8">
    <td data-id="P1KGtWQckX">gVisor</td>
    <td data-id="hlbY44D4xc">默认systrap无nested依赖</td>
    <td data-id="eCaye4iKYw">官方platform文档</td>
  </tr>
  <tr data-id="IxWUD7_G_F" data-row-size="48">
    <td data-id="sPNfgoWI46">E2B runtime + metal / 原生FC</td>
    <td data-id="K_kn4DQR-I">metal提供KVM环境，自管平台与存储</td>
    <td data-id="G7hW8IMORz">开源runtime与EC2部署方式</td>
  </tr>
  <tr data-id="OhDuhwMADj">
    <td data-id="vBhLutzDhq">Lambda MicroVMs</td>
    <td data-id="AI1K6nzQjB">China Region Available</td>
    <td data-id="djs-xvtgmB">Kepler Tenant FAQ</td>
  </tr>
  <tr data-id="iQLvhb9D3v">
    <td data-id="fdTF7VqblK">AgentCore</td>
    <td data-id="wzx_YxVrjd">中国区已上线；Runtime Instances 8/6 GA的9个Region不含中国区</td>
    <td data-id="km5LiZU_nK">Launch Blog；Instances GA公告与Supported Regions</td>
  </tr>
  <tr data-id="Ud5U3YDdNx" data-row-size="45">
    <td data-id="o4UKuB9gOa">Nitro Sandboxes</td>
    <td data-id="coxSPxv_EM">未列中国区日期</td>
    <td data-id="Sa8XiKtdAX">Launch Wiki</td>
  </tr>
  <tr data-id="klowvCKysKXsRWEl6BvgL">
    <td data-id="q9sMkpCnCJxl93yL4TK_N">(无嵌套的普通 x86 VM 上跑 Firecracker, AgentENV 支持)</td>
    <td data-id="i-dROaJSQi6rJbAXWoExx"><strong>实测可用(实验性)</strong>:m8id.8xlarge 未开嵌套,自编 PVM 宿主内核后 AgentENV 400 个沙箱全部可用、无嵌套数量上限;启动/恢复/fork 与 metal 同级;缺页慢 10 倍、系统调用慢 4 倍。官方预编译内核在 EC2 上无 ENA 驱动,需以 AL2023 config 自编并自行维护补丁</td>
    <td data-id="Y8I9puhyCQzeniJZKO-xw">PVM(无嵌套的普通 x86 VM 上跑 Firecracker,AgentENV 支持)</td>
  </tr>
</table>

​

**NOTE：** 实测(2026-10):BJS / ZHY 全部机型 `RunInstances` 带 `NestedVirtualization` 均返回 `UnsupportedOperation ... not supported in this Region`(Region 级);`describe-instance-types` 会误报支持,以 RunInstances 为准。

​

**中国区现在优先落地 Agentcore 及 EKS / E2B / 原生FC自建路径**；

全球EC2的嵌套虚拟化支持KVM和Hyper-V，官方实例族包括：

- 通用：M7i、M7i-flex、M8i、M8id、M8i-flex。
- 计算：C7i、C7i-flex、C8i、C8id、C8i-flex。
- 内存：R7i、R7iz、R8i、R8id、R8i-flex、X8i。
- 存储：I7i、I7ie。

来源：[EC2 nested virtualization](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/amazon-ec2-nested-virtualization.html)。

### 其他中国云：官方文档口径


<table data-id="SHT40iDYe2" data-col-sizes="0,576">
  <tr data-id="_B6gyD0ehJ">
    <th data-id="4vlSedW8UL">云平台</th>
    <th data-id="KVBNRA5yJe">官方文档所列路径</th>
  </tr>
  <tr data-id="JqtJJcM800">
    <td data-id="8tO4vv_DYp">Azure中国</td>
    <td data-id="SSs1MYlBOq">Dlsv6支持Nested Virtualization</td>
  </tr>
  <tr data-id="YJS2HD_fFX">
    <td data-id="D4x1rWdFmr">阿里云</td>
    <td data-id="7Fiovz33nv">迁移文档称普通ECS不支持嵌套虚拟化</td>
  </tr>
  <tr data-id="wIpkOcfcVZ">
    <td data-id="2YxNat88iX">腾讯云</td>
    <td data-id="XXHCvv3q1B">选型文档推荐裸金属运行KVM/OpenStack</td>
  </tr>
</table>

来源：[Azure Dlsv6](https://docs.azure.cn/en-us/virtual-machines/sizes/general-purpose/dlsv6-series)、[阿里云迁移准备](https://help.aliyun.com/zh/smc/user-guide/preparing-for-server-migration)、[腾讯云选型](https://cloud.tencent.com/document/product/213/58069)。

​

​

​
