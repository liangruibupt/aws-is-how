# E2B 与 AgentCore Runtime API 对照：管理层与运行时调用

核对日期：2026-09-20。

用途：帮助客户判断现有 E2B 调用迁移到 AgentCore Runtime 时，哪些操作有相近接口，哪些操作需要客户应用补充实现。本文按常用的 Runtime microVM 会话模式对齐。

E2B 列主要使用 Python SDK 方法名，必要处使用公开 REST API。Runtime 列使用 AWS API 操作名。开发者或客户应用调用这些接口；E2B 服务和 AgentCore Runtime 分别管理各自的执行环境。表中的“相近”仅表示功能目标相近，不代表 SDK、网络协议、请求参数或返回值兼容。

`sbx` 表示 E2B Sandbox 实例。E2B 的 Template 与 Runtime 的部署资源属于可复用环境定义；E2B Sandbox 与 Runtime Session 才是本表重点比较的隔离执行实例。

\*\*先区分两种分类：\*\*本表按客户的使用阶段分为“管理层”和“运行时调用”。AWS 还在服务接口上划分控制面与数据面：开发者通过 `bedrock-agentcore-control` 管理部署，客户应用通过 `bedrock-agentcore` 调用 Runtime。E2B 的 Sandbox 创建、暂停、终止虽然通常发生在应用运行时，仍属于 E2B 的沙箱生命周期控制接口；命令、PTY、文件操作则涉及沙箱内服务。因此，两家的控制面/数据面边界不能机械对齐。

## 1. 管理层：开发者或 CI/CD 管理环境与部署

本层的对象是 E2B 模板与 AgentCore Runtime 部署资源，通常在处理终端用户请求之前准备好。开发者发布一次环境后，客户应用可以基于该环境创建多个隔离执行实例。

| 调用方及操作              | E2B 常见 API                                                                | AgentCore Runtime 常见 API                                                                                                                      | 对应关系与差异                                                                         |
| ------------------- | ------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------- |
| 开发者准备、发布可复用环境       | `Template.build(...)`                                                     | `CreateAgentRuntime`                                                                                                                          | 功能相近。E2B 服务构建模板；开发者先构建镜像或准备代码包，再由 Runtime 部署。`CreateAgentRuntime` 本身不是镜像构建 API。 |
| 开发者更新环境或应用版本        | 再次 `Template.build(...)`                                                  | `UpdateAgentRuntime`                                                                                                                          | E2B 服务产生新的模板构建；Runtime 服务产生新的部署版本。两者都不等于给现有运行进程打补丁。                             |
| 开发者查询、列举环境定义        | `GET /templates/{templateID}`；`GET /v2/templates`                         | `GetAgentRuntime`；`ListAgentRuntimes`                                                                                                         | 两边查询的都是可复用环境定义，不能将其当作运行实例列表。                                                    |
| 开发者管理版本和发布别名        | 模板构建 ID、模板 tags；`POST /templates/tags`                                    | `ListAgentRuntimeVersions`；`CreateAgentRuntimeEndpoint`；`UpdateAgentRuntimeEndpoint`                                                          | 功能相近。E2B tags 指向模板构建；Runtime Endpoint 指向部署版本，应用可通过 `qualifier` 选择 Endpoint。     |
| 开发者删除环境定义           | `DELETE /templates/{templateID}`                                          | `DeleteAgentRuntime`                                                                                                                          | 删除的都是定义层资源；这行不对应应用停止单个 Sandbox/Session。                                         |
| 开发者查询、删除发布入口        | 模板 tags 查询/删除：`GET /templates/{templateID}/tags`；`DELETE /templates/tags` | `GetAgentRuntimeEndpoint`；`ListAgentRuntimeEndpoints`；`DeleteAgentRuntimeEndpoint`                                                            | E2B tags 与 Runtime Endpoint 只在发布别名用途上相近；两者都不是运行实例。                              |
| 开发者配置 Runtime 部署默认值 | 无完全同层的对应；E2B 应用通常在创建 Sandbox 或执行命令时传入参数，见下方差异表                            | `CreateAgentRuntime` / `UpdateAgentRuntime`：`environmentVariables`、`networkConfiguration`、`lifecycleConfiguration`、`filesystemConfigurations` | Runtime 开发者通过控制面设置部署环境；单会话/单命令的设置不能直接视为部署默认值。                                   |

## 2. 运行时调用：客户应用使用已经发布的环境

### 2.1 客户应用管理 Sandbox / Session 生命周期

本组包括客户应用在一次业务任务开始、继续和结束时调用的接口。E2B 服务管理 Sandbox；Runtime 服务管理 Session 和对应的计算环境。客户应用不能用 Runtime 部署资源的 CRUD 接口代替会话操作。

| 调用方及操作        | E2B 常见 API                                           | AgentCore Runtime 常见 API                                                          | 对应关系与差异                                                                                      |
| ------------- | ---------------------------------------------------- | --------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- |
| 应用创建新的隔离执行实例  | `Sandbox.create(...)`                                | `InvokeAgentRuntime`，传入新的 `runtimeSessionId`                                      | E2B 服务显式创建 Sandbox；Runtime 服务在首次调用时创建 Session 并启动计算环境，同时调用已部署的应用。应用需要预先拥有 Runtime ARN。       |
| 应用连接、继续使用实例   | `Sandbox.connect(sandbox_id)`                        | `InvokeAgentRuntime`，复用原 `runtimeSessionId`                                       | 功能相近。Runtime 调用会执行应用请求；它不是单纯取得一个客户端连接对象。已停止会话的状态恢复见下文。                                       |
| 应用列举实例、读取实例状态 | `Sandbox.list()`；`sbx.get_info()`；`sbx.is_running()` | 当前公开 Runtime microVM API 中没有一组直接对应的会话列表/详情接口                                      | 应用需维护 Session ID 和业务状态，并结合日志、指标观察运行情况。`GetAgentRuntime`/`ListAgentRuntimes` 返回部署资源，不是单个会话状态。 |
| 应用停止实例        | `sbx.kill()`                                         | `StopRuntimeSession`                                                              | 仅“停止计算”目标相近。E2B kill 后原 Sandbox 不能恢复；Runtime Session ID 仍可再次调用，已配置的持久目录也可能保留。                |
| 应用暂停并恢复工作状态   | `sbx.pause()`；`Sandbox.connect(id)`                  | `StopRuntimeSession` + 再次 `InvokeAgentRuntime`；开发者预先配置 `filesystemConfigurations` | 不完全等价。E2B 默认保存文件、内存和进程状态；Runtime 停止计算后重新启动环境，托管 Session Storage 只保留指定目录，不恢复原进程和内存。           |
| 应用创建快照、分叉实例   | `sbx.create_snapshot(...)`；`sbx.fork(...)`           | 无直接对应的运行中会话内存快照 / fork API                                                        | Runtime 版本记录的是部署定义，不是运行进程快照。应用复制工作目录不能视为完整 fork。                                             |

### 2.2 客户应用执行任务、访问文件与终端

| 调用方及操作                          | E2B 常见 API                                                                 | AgentCore Runtime 常见 API                                              | 对应关系与差异                                                                                                   |
| ------------------------------- | -------------------------------------------------------------------------- | --------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------- |
| 应用提交 Agent 任务                   | 无统一的 Agent 调用接口；应用可通过 `sbx.commands.run(...)` 启动 Agent CLI，或调用开发者在沙箱内提供的服务 | `InvokeAgentRuntime`                                                  | Runtime 服务将请求交给已部署的 Agent 应用，由 Agent 应用处理任务。该接口既能触发新会话创建，也用于已有会话中的后续业务调用。                                 |
| 应用执行 Shell 命令、安装依赖、运行测试或 Git 操作 | `sbx.commands.run(...)`；也有 `sbx.git.clone(...)` 等便捷方法                      | `InvokeAgentRuntimeCommand`                                           | 较直接的功能对应。Runtime 在 Agent 所在的同一会话容器内执行命令；开发者需提供所需的 Python、Git、npm 等工具。                                     |
| 应用接收命令的流式输出                     | `sbx.commands.run(..., on_stdout=..., on_stderr=...)`                      | `InvokeAgentRuntimeCommand` 的事件流                                      | 两边都能流式返回输出；Runtime 使用 `contentStart`、`contentDelta`、`contentStop`，客户端需适配事件结构和退出码。                         |
| 应用打开交互终端、发送输入、重新连接              | `sbx.pty.create(...)`；`sbx.pty.send_stdin(...)`；`sbx.pty.connect(...)`     | `InvokeAgentRuntimeCommandShell`，通过 WebSocket 连接                      | 较直接的功能对应。应用需保存 Runtime Session ID 和 `shellId` 才能重连同一终端。这个接口与一次性的 `InvokeAgentRuntimeCommand` 不同。          |
| 应用执行 Python/JS 代码片段             | `sbx.run_code(...)`，来自 E2B Code Interpreter SDK                            | `InvokeAgentRuntimeCommand` 执行解释器；或 `InvokeAgentRuntime` 调用开发者自建的执行入口 | 部分对应。Runtime 能运行代码，但不会自动提供 E2B 的有状态 Notebook kernel、变量上下文及富结果对象。开发者需自建这些语义，或另行选择 AWS Code Interpreter 服务。 |
| 应用读取、写入文件和管理目录                  | `sbx.files.read/write/list/remove/make_dir(...)`                           | `InvokeAgentRuntimeCommand` 执行文件操作；或开发者自建文件处理入口                       | Runtime 没有直接对应的 `files.*` API。应用需处理内容传输、二进制编码、返回格式；大文件可由应用结合 S3 或挂载文件系统传输。                                |
| 应用管理后台进程                        | `sbx.commands.run(..., background=True)`；`commands.list/kill/connect(...)` | 应用自行管理容器进程或后台任务，可结合 `InvokeAgentRuntimeCommand`                       | Runtime 没有直接对应 E2B `CommandHandle` 的进程管理 API。应用还需按 Runtime 的后台任务机制报告忙碌状态。                                 |
| 应用访问实例内启动的 Web 服务               | `sbx.get_host(port)`                                                       | 没有任意端口的 `get_host` 等价接口；应用使用 Runtime 的调用入口或受支持的 WebSocket 入口          | E2B 服务可提供沙箱端口访问地址；Runtime 通过规定的应用协议入口提供访问。`CreateAgentRuntimeEndpoint` 不是任意端口代理。                          |
| 应用查询实例资源指标                      | `sbx.get_metrics()`                                                        | CloudWatch `GetMetricData` 等接口，而非 Runtime 自身的指标查询 API                 | 应用需使用 CloudWatch 查询 Runtime 指标，并按实际可用维度筛选；不能默认获得与 E2B 完全相同的单实例指标结构。                                       |

### 2.3 客户应用的实例配置与开发者的部署配置：跨层差异

以下三项无法按同一层级直接对齐。左侧多由客户应用针对实例或命令设置，右侧列出的 Runtime 配置 API 由开发者或 CI/CD 在管理层调用；这不表示应用每次执行任务都应更新 Runtime 部署。

| 调用方及操作           | E2B 常见 API                                                                         | AgentCore Runtime 常见 API                                                     | 对应关系与差异                                                                                                           |
| ---------------- | ---------------------------------------------------------------------------------- | ---------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| 应用设置超时，开发者配置生命周期 | `Sandbox.create(timeout=...)`；`sbx.set_timeout(...)`                               | `CreateAgentRuntime` / `UpdateAgentRuntime` 的 `lifecycleConfiguration`       | 配置层级不同。E2B 应用可修改某个 Sandbox 从当前时刻起的 TTL；Runtime 开发者配置 `idleRuntimeSessionTimeout`、`maxLifetime`，不是同等的单会话 TTL 修改接口。 |
| 应用或开发者设置环境变量     | `Sandbox.create(envs=...)`；`commands.run(..., envs=...)`                           | `CreateAgentRuntime` / `UpdateAgentRuntime` 的 `environmentVariables`；命令内设置变量 | E2B 提供实例级/命令级设置；Runtime 上述配置属于部署环境。应用若需单次命令变量，可在命令内设置；该设置不会自动修改 Agent 进程或后续新 Shell 的环境。                           |
| 应用或开发者配置网络       | `Sandbox.create(network=..., allow_internet_access=...)`；`sbx.update_network(...)` | `CreateAgentRuntime` / `UpdateAgentRuntime` 的 `networkConfiguration`         | 两边都能配置网络，但作用范围和策略表达不同。E2B 的单 Sandbox 出站规则不能直接映射为 Runtime 的 PUBLIC/VPC 与安全组配置。                                     |

客户应用与开发者需要分别处理的三个重点：

1. 应用执行命令时，`commands.run()` 与 `InvokeAgentRuntimeCommand` 最容易做功能适配；应用打开交互终端时，E2B PTY 与 Runtime Command Shell 也有明确对应。
2. 开发者调用 `CreateAgentRuntime` 创建部署资源；应用调用 `InvokeAgentRuntime` 并传入新 Session ID 才会按需启动执行实例。两步不能合并理解成 `Sandbox.create()` 的直接替代。
3. 应用迁移暂停恢复、快照、文件传输、后台进程和端口访问时，需要单独处理行为差异。功能相近不构成 E2B 协议兼容声明。

## 3. 开发者能否通过 Provider 实现 Runtime 兼容 SDK

结论：开发者可以基于 AgentCore Runtime 实现兼容 E2B 调用风格的 SDK；但本次核对的 E2B 核心 Python/TypeScript SDK 没有公开的、可注册替代沙箱后端的 Provider 接口。开发者需要自建兼容 SDK，或实现能接受原版 E2B SDK 请求的服务端适配层。

### 3.1 E2B SDK 提供连接配置，但没有公开的后端 Provider 插槽

本次检查固定到 E2B 官方仓库提交 `ccaf9fc0ffe6ac39c7ec786af7608ab1de19467b`，其 Python 和 TypeScript 核心 SDK 包版本均标为 `2.51.0`。这个结论针对所检查的源码，不构成未来版本的保证。

| 开发者关心的扩展能力              | 源码中的实际行为                                                                                              | 对 Runtime 适配的含义                                                            |
| ----------------------- | ----------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| 开发者注册 `RuntimeProvider` | 本次检查的公开构造参数、客户端绑定逻辑及 Sandbox 初始化逻辑中，没有发现可替换整个沙箱后端的 Provider 注册接口                                      | 开发者不能直接给原版 `Sandbox.create()` 传入自定义 `provider=` 并期待 SDK 自动改用 AWS API。      |
| 开发者修改 API 地址            | SDK 提供 `domain`、API URL、Sandbox URL 等连接配置；Python 的 `api_url` 注释还标明 “For internal use only”            | 开发者可以调整请求目的地，但目标服务仍须理解 E2B 请求。客户端不会因此自动适配 SigV4、Runtime Session 和 AWS 事件流。 |
| 开发者使用统一 `E2B(...)` 客户端  | SDK 将连接参数绑定到原有 Sandbox、Template 等资源类                                                                  | 开发者获得的是配置复用，并不是另一套后端实现。                                                    |
| SDK 执行命令、文件和 PTY 操作     | Python Sandbox 直接创建 Filesystem、Commands、Pty 客户端；TypeScript Sandbox 直接创建 ConnectRPC transport，再创建对应客户端 | 原版 SDK 依赖 E2B 沙箱内 `envd` 服务的接口契约，开发者只实现创建/删除 Sandbox 的 REST 路由还不够。         |

E2B 官方也提供名为 Provider 的上层集成，例如实验性的 `@e2b/ai-sdk-sandbox`。它实现的是 Vercel AI SDK 7 的 Sandbox 接口，即“E2B 作为该框架的 Provider”，不是“E2B 核心 SDK 接受任意 Provider”。如果客户使用这样的框架抽象，开发者可以评估在框架层并列实现 Runtime Provider。

### 3.2 开发者可以选择的三条实现路径

| 实现路径                            | 客户应用需要改什么                            | 开发者负责的实现                                                                  | 适用情况                                           |
| ------------------------------- | ------------------------------------ | ------------------------------------------------------------------------- | ---------------------------------------------- |
| 自建 E2B 风格兼容 SDK，建议优先考虑          | 客户替换 import 和 AWS 配置；受支持的方法调用尽量保持不变  | 开发者实现 Sandbox、Commands、Files、Pty 等公开接口，并将它们映射到 Runtime                    | 客户可以改依赖，希望尽量复用已有业务代码。                          |
| 自建 E2B 协议兼容服务                   | 客户保留指定版本的原版 E2B SDK，修改服务地址及凭证配置      | 开发者实现所需生命周期 REST、envd ConnectRPC/文件传输、鉴权和事件流；如需 `run_code()`，还需处理代码执行服务接口 | 客户要求保留原版 SDK，愿意承担更大的服务端兼容范围。                   |
| 在上层 Agent 框架实现 Runtime Provider | 客户在框架的 Sandbox/Backend 配置中选择 Runtime | 开发者实现框架定义的接口，并声明不支持的能力                                                    | 客户的业务本来就通过统一框架接口使用沙箱。此路径提供框架兼容，不承诺 E2B SDK 兼容。 |

建议开发者为第一条路径自定义一个内部 `SandboxBackend` 接口，并分别实现 `E2BBackend` 与 `AgentCoreRuntimeBackend`。这是自建 SDK 的设计，不是 E2B 官方已有的 Provider API。开发者使用组合和适配可以减少对 E2B 私有属性、内部 transport 及继承细节的依赖。

以下代码仅表达拟议接口，`runtime_sandbox` 是示意包名，本文没有创建或发布该软件包：

```python
# 客户原来的调用
# from e2b import Sandbox

# 客户改用拟议的 Runtime 兼容 SDK
from runtime_sandbox import Sandbox

sbx = Sandbox.create(template="python-tools")
try:
    sbx.files.write("/mnt/workspace/hello.py", "print(42)")
    result = sbx.commands.run("python /mnt/workspace/hello.py")
    print(result.stdout)
finally:
    sbx.kill()
```

### 3.3 开发者仍需分开实现管理层与运行时调用

管理层：开发者或 CI/CD 预先构建容器，使用 `CreateAgentRuntime` / `UpdateAgentRuntime` 发布，再维护 `template 名称 → Runtime ARN、版本/Endpoint` 的映射。容器中的适配处理程序提供初始化和必要的文件操作；开发者不必让每次 Sandbox 创建都触发镜像构建或 Runtime 部署。

调用时：客户应用调用兼容 SDK；兼容 SDK 解析模板映射，生成符合 Runtime 要求的 Session ID，并通过 `InvokeAgentRuntime` 调用容器中由开发者实现的初始化入口。该入口应执行确定性的初始化，不需要调用模型。兼容 SDK 后续把命令交给 `InvokeAgentRuntimeCommand`，把交互终端连接交给 `InvokeAgentRuntimeCommandShell`，把结果转换为约定的 E2B 风格对象。

如果开发者需要跨进程、跨应用节点支持 `connect/list/get_info/kill`，开发者应提供共享的会话登记与状态管理组件。仅在某个 Python 进程内存中保存映射，不足以实现这些跨客户端语义。登记组件只应声称列举它所管理的会话；它保存的业务状态不自动等于 Runtime 实时计算状态。

### 3.4 开发者应明确每项兼容承诺

| 客户应用需要的能力                | 开发者可以采用的实现                                        | 开发者需要验证或声明的边界                                                                   |
| ------------------------ | ------------------------------------------------- | ------------------------------------------------------------------------------- |
| 前台命令与流式输出                | 兼容 SDK 适配 `InvokeAgentRuntimeCommand`             | 开发者验证 stdout/stderr、退出码、异常、超时、流式回调；不能只比较方法名。                                    |
| 文件读写                     | 开发者在容器中提供文件处理程序，或由兼容 SDK 通过命令执行文件操作               | 开发者验证文本/二进制、路径、文件大小和错误类型。                                                       |
| 交互终端                     | 兼容 SDK 适配 Runtime Command Shell                   | 开发者逐项验证输入输出、重连、终端尺寸等操作；不要仅凭“都支持终端”承诺整个 E2B PTY API 等价。                          |
| `create/connect`         | 兼容 SDK 与会话登记组件管理 Sandbox ID 到 Runtime Session 的映射 | 开发者定义初始化、并发调用、停止后连接和失效行为。                                                       |
| `kill`                   | 兼容组件使自己的 Sandbox ID 失效，并调用 `StopRuntimeSession`   | 仅调用 Stop 不等价于 E2B kill；开发者需另行定义共享失效记录、清理和后续连接行为，不能声称 Runtime 原生永久删除了单个 Session。 |
| `set_timeout`            | 若开发者承诺单 Sandbox TTL，需要额外的计时与回收控制器                 | 本地进程退出后就消失的计时器不足以兑现跨客户端 TTL；不应将 TTL 静默改成部署级 idle timeout。                       |
| 有状态 `run_code`           | 开发者在 Runtime 容器中部署并管理 kernel/代码执行服务               | 每次调用 `python -c` 不会保留上次解释器变量，不能冒充 E2B 有状态代码执行。                                  |
| 后台进程、句柄与重连               | 开发者在容器中实现进程管理程序，并由兼容 SDK 访问                       | 前台命令接口不自动提供 E2B 后台进程句柄；开发者需处理进程状态、日志、stdin、取消与会话忙碌状态。                           |
| `pause/fork` 内存语义、任意端口访问 | 初版兼容 SDK 明确标为不支持，或使用另行设计的扩展能力                     | 文件持久化不等价于内存快照；Runtime 调用入口不等价于 E2B 任意端口访问地址。                                    |

建议开发者先锁定一个 E2B SDK 版本和明确的 API 子集，用同一组契约测试分别检查 E2B 与 Runtime 实现的可观察行为。开发者在文档中将能力标为“兼容”“有限兼容”“不支持”，不支持的调用应明确报错。本文提出的是实现方案，未对拟议兼容 SDK 做实现或实测。

## 4. 客户应用调用 InvokeAgentRuntime 的认证与授权

`InvokeAgentRuntime` 支持 IAM SigV4 与 OAuth 2.0 / JWT Bearer Token 两种入站方式。AWS 官方文档说明，两种方式不能在同一个 Runtime 版本的入站配置中同时启用；开发者可以发布不同认证配置的版本，并通过指向相应版本的 Endpoint 提供入口。

### 4.1 客户应用如何认证，服务如何授权

| 对比项             | IAM SigV4                                                                                    | OAuth 2.0 / JWT Bearer Token                                                                                  |
| --------------- | -------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- |
| 客户端证明什么身份       | AWS IAM 用户、角色或 STS 临时角色会话的身份                                                                 | 受信任 IdP 签发的 JWT 所代表的用户或应用身份                                                                                   |
| 客户端如何发请求        | AWS SDK 使用凭证链获得凭证并执行 SigV4 签名                                                                | HTTP 客户端发送 `Authorization: Bearer <JWT>`                                                                      |
| 开发者如何配置 Runtime | 开发者使用默认 IAM 入站模式，配置调用方权限                                                                     | 开发者通过 `CreateAgentRuntime` / `UpdateAgentRuntime` 的 `authorizerConfiguration.customJWTAuthorizer` 配置信任来源与校验条件 |
| AWS 服务如何认证      | AWS 服务校验签名和 AWS 凭证                                                                           | Runtime 的入站 authorizer 校验 JWT 签名、有效期、可信签发方及配置的 claims                                                         |
| AWS 服务如何授权调用    | AWS 评估调用主体的 IAM 权限及适用的资源策略、组织/边界限制；Runtime 和被调用 Endpoint 的授权都需满足要求                           | 入站 authorizer 按 `allowedAudience`、`allowedClients`、`allowedScopes`、`customClaims` 等配置限制访问；应用继续负责业务资源权限        |
| SDK 实现建议        | 兼容 SDK 使用 `boto3.client('bedrock-agentcore').invoke_agent_runtime(...)`，优先采用工作负载角色或 STS 临时凭证 | 兼容 SDK 使用 HTTPS 客户端和 token 获取/刷新逻辑；AWS 官方说明标准 AWS SDK 的 `InvokeAgentRuntime` 调用路径不直接用于 OAuth                  |
| 常见场景            | 客户后端、内部服务、AWS 上的兼容服务                                                                         | 用户通过 Cognito、Okta、Entra ID 等 IdP 登录后直接调用，或使用应用级 OAuth 授权                                                      |

JWT 配置使用 `discoveryUrl` 指向 OIDC discovery 文档。开发者至少需要设置 audiences、clients、scopes、custom claims 中的一类限制；如果开发者同时设置多类，authorizer 会验证所有已设置的类别。`allowedScopes` 列表内部按至少匹配一个 scope 校验，不应误写为 JWT 必须包含列表中的所有 scope。

### 4.2 调用者、Runtime 执行角色与业务用户分别拥有什么权限

| 角色                           | 负责的操作与权限边界                                                                                                                                                                           |
| ---------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 开发者 / CI/CD 的部署角色            | 开发者通过该角色调用 `CreateAgentRuntime`、`UpdateAgentRuntime`、Endpoint 管理等控制面接口，按需传递执行角色。客户业务应用通常不需要这些部署权限。                                                                                   |
| 客户应用 / 兼容服务的调用角色             | 该角色在 IAM 模式下需要 `bedrock-agentcore:InvokeAgentRuntime`。如果兼容 SDK 还调用命令、终端、停止接口，管理员应分别授予 `InvokeAgentRuntimeCommand`、`InvokeAgentRuntimeCommandShell`、`StopRuntimeSession` 等权限，并限定目标资源。 |
| Runtime 执行角色（部署中的 `roleArn`） | Agent 应用在运行环境内通过该角色访问 S3、Bedrock 等 AWS 服务。该角色的权限不会自动赋予外部调用者调用 Runtime 的权利，也不自动代表终端用户的业务权限。                                                                                           |
| 已认证的业务用户 / 租户                | 客户后端或适配服务维护该用户可访问哪些 Sandbox ID、Session ID、文件及任务，并在每次请求时检查归属。Runtime 会话隔离不等价于用户到会话的访问授权。                                                                                              |

在 IAM 模式下，管理员应关注 Runtime ARN 与被调用 Endpoint ARN 两级资源的授权。跨 AWS 账户访问时，调用方策略以及目标 Runtime、Endpoint 的跨账户资源策略都要配齐；只给 Runtime 一处添加资源策略可能仍被拒绝。

如果可信后端使用 `X-Amzn-Bedrock-AgentCore-Runtime-User-Id` 代表某个业务用户发起 IAM 请求，调用角色还需要 `bedrock-agentcore:InvokeAgentRuntimeForUser`。该 header 中的用户 ID 是调用者提供的标识；可信后端必须从已经验证的身份中取得它，不能将任意客户端字符串当成已经验证的用户身份。

### 4.3 开发者如何在 E2B 风格兼容 SDK 中处理认证

E2B API Key、AWS SigV4 凭证和 OAuth JWT 不是可互换的凭证。开发者可以在自建 SDK 内部将沙箱后端选择与认证实现分开，例如自定义 `AgentCoreRuntimeBackend` 和认证组件；这些都是拟议设计，不是 E2B 官方 Provider 接口。

| 客户的使用方式                        | 客户应用向谁提交凭证                            | 开发者应如何实现                                                                                        |
| ------------------------------ | ------------------------------------- | ----------------------------------------------------------------------------------------------- |
| 客户后端使用自建 Runtime SDK 直连 AWS    | 客户端 SDK 使用该后端自己的 AWS 凭证链              | 兼容 SDK 调用 AWS SDK，由 AWS SDK 签名和管理可刷新的角色凭证；客户无需 E2B API Key。                                     |
| 客户应用使用 JWT 直连配置了 JWT 的 Runtime | 客户 HTTP 客户端向 Runtime 提交可信 IdP 签发的 JWT | 兼容 SDK 实现 token 获取/刷新与 HTTP Bearer 调用，并单独处理会话归属授权。                                              |
| 客户保留原版 E2B SDK，访问自建协议兼容服务      | 原版 SDK 向兼容服务提交由该服务签发或接受的 API Key      | 兼容服务先验证 API Key、租户、Sandbox 归属与操作权限，再使用自身角色或受控的 AssumeRole 凭证调用 AWS。E2B 官方签发的 key 不会自动获得 AWS 权限。 |

对于“兼容服务统一调用 Runtime”的方案，Runtime 在 IAM 模式下看到的调用主体通常是兼容服务的角色。兼容服务必须先完成终端用户/租户授权；仅依赖该角色拥有 `InvokeAgentRuntime` 权限，无法区分两个使用相同服务角色的客户。

初版兼容 SDK 如果主要供 AWS 后端调用，建议开发者优先实现 IAM 路径，再按客户需求增加 JWT 路径。开发者不能假设一个 JWT 配置会自动适配所有 AWS SDK 操作。官方 Runtime Command Shell 文档单独提供了 OAuth 调用示例；其他操作仍应按实际接口、SDK 和权限要求逐项验证。

本文讨论的是调用 Runtime 的入站认证。Agent 应用随后使用执行角色访问 AWS、或借助 AgentCore Identity 获取第三方 OAuth/API Key，属于出站访问，开发者需要另行配置。

## 附录：客户应用调用 E2B 生命周期 REST API

下表只列 E2B 生命周期控制接口。E2B SDK 的命令、PTY、文件和代码执行还涉及沙箱内服务；不能将它们都理解成 `api.e2b.app` 上同一组生命周期 REST 接口。公开 OpenAPI 文档和不同 SDK 版本可能使用不同路由；开发者实现兼容服务时，必须以锁定版本实际发送的请求为准。

| 客户应用的操作          | E2B SDK                    | E2B REST API                                                                                              |
| ---------------- | -------------------------- | --------------------------------------------------------------------------------------------------------- |
| 应用创建 Sandbox     | `Sandbox.create(...)`      | 公开 OpenAPI 列有 `POST /sandboxes`；本次检查的 Python SDK 2.51.0 源码使用 `POST /v2/sandboxes`                         |
| 应用列举 Sandbox     | `Sandbox.list(...)`        | `GET /v2/sandboxes`                                                                                       |
| 应用读取 Sandbox 信息  | `sbx.get_info()`           | `GET /sandboxes/{sandboxID}`                                                                              |
| 应用连接或恢复 Sandbox  | `Sandbox.connect(id)`      | 公开 OpenAPI 列有 `POST /sandboxes/{sandboxID}/connect`；本次检查的 Python SDK 源码使用 v2 connect；REST 另有 `/resume` 接口 |
| 应用终止 Sandbox     | `sbx.kill()`               | `DELETE /sandboxes/{sandboxID}`                                                                           |
| 应用暂停 Sandbox     | `sbx.pause()`              | `POST /sandboxes/{sandboxID}/pause`                                                                       |
| 应用修改 Sandbox TTL | `sbx.set_timeout(...)`     | `POST /sandboxes/{sandboxID}/timeout`                                                                     |
| 应用读取 Sandbox 指标  | `sbx.get_metrics(...)`     | `GET /sandboxes/{sandboxID}/metrics`                                                                      |
| 应用创建快照           | `sbx.create_snapshot(...)` | `POST /sandboxes/{sandboxID}/snapshots`                                                                   |
| 应用分叉 Sandbox     | `sbx.fork(...)`            | `POST /sandboxes/{sandboxID}/fork`                                                                        |
| 应用更新 Sandbox 网络  | `sbx.update_network(...)`  | `PUT /sandboxes/{sandboxID}/network`                                                                      |

## 附录：客户应用与开发者的调用约定

- 客户应用通过 `boto3.client('bedrock-agentcore')` 调用数据面 API，例如 `invoke_agent_runtime`、`invoke_agent_runtime_command`、`stop_runtime_session`。
- 开发者通过 `boto3.client('bedrock-agentcore-control')` 调用部署管理 API，例如 `create_agent_runtime`、`update_agent_runtime`、`get_agent_runtime`、`list_agent_runtimes`、`delete_agent_runtime`。
- 客户应用通过 WebSocket/支持的客户端连接 `InvokeAgentRuntimeCommandShell`；不要从 AWS 操作名推导出一定存在同名的普通 boto3 请求方法。
- E2B 的 `run_code()` 来自 `e2b-code-interpreter` 扩展。AWS 的 `InvokeCodeInterpreter` 属于独立的 AgentCore Code Interpreter 服务，不是 AgentCore Runtime API。
- Runtime Managed Session Storage 在本次查阅的官方文档中仍标为 Preview，适用于 microVM Runtime。Runtime 只持久化配置的目录；文档还规定无调用 14 天后重置、Runtime 版本更新后清空等生命周期边界。客户不能将其当作 E2B 默认内存快照的等价实现。
- 本文依据公开文档整理，没有对每项 API 执行实测。SDK 版本、地区和运行环境部署时间可能影响接口可用性。AWS 文档说明，2026-03-17 之前部署的 Agent 需要重新部署后才能使用命令执行功能。

## 官方来源

1. [E2B Python Sandbox SDK](https://docs.e2b.dev/sdk-reference/python-sdk/v2.37.1/sandbox_sync)
2. [E2B Code Interpreter Python SDK](https://docs.e2b.dev/sdk-reference/code-interpreter-python-sdk/v2.9.0/code_interpreter)
3. [E2B 公开 OpenAPI 定义](https://docs.e2b.dev/openapi-public.yaml)
4. [E2B 模板构建](https://docs.e2b.dev/template/build)
5. [E2B 暂停与恢复](https://docs.e2b.dev/sandbox/persistence)
6. [E2B 沙箱端口访问](https://docs.e2b.dev/network/public-url)
7. [Runtime 会话生命周期](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-sessions.html)
8. [Runtime Shell 执行模式](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-shell-execution.html)
9. [Runtime InvokeAgentRuntimeCommand](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-execute-command.html)
10. [Runtime 交互式终端](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-get-started-command-shell.html)
11. [Runtime 文件系统配置](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-filesystem-configurations.html)
12. [Runtime 生命周期设置](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-lifecycle-settings.html)
13. [AgentCore 控制面 API 清单](https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_Operations.html)
14. [AgentCore 数据面 API 清单](https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_Operations.html)
15. [E2B Python 连接配置源码（固定提交）](https://github.com/e2b-dev/E2B/blob/ccaf9fc0ffe6ac39c7ec786af7608ab1de19467b/packages/python-sdk/e2b/connection_config.py)
16. [E2B Python Sandbox 初始化源码（固定提交）](https://github.com/e2b-dev/E2B/blob/ccaf9fc0ffe6ac39c7ec786af7608ab1de19467b/packages/python-sdk/e2b/sandbox_sync/main.py)
17. [E2B Python 生命周期请求源码（固定提交）](https://github.com/e2b-dev/E2B/blob/ccaf9fc0ffe6ac39c7ec786af7608ab1de19467b/packages/python-sdk/e2b/sandbox_sync/sandbox_api.py)
18. [E2B TypeScript Sandbox 与 ConnectRPC transport（固定提交）](https://github.com/e2b-dev/E2B/blob/ccaf9fc0ffe6ac39c7ec786af7608ab1de19467b/packages/js-sdk/src/sandbox/index.ts)
19. [E2B 统一 Python 客户端的资源绑定（固定提交）](https://github.com/e2b-dev/E2B/blob/ccaf9fc0ffe6ac39c7ec786af7608ab1de19467b/packages/python-sdk/e2b/client.py)
20. [E2B 为 Vercel AI SDK 提供的 Sandbox Provider](https://docs.e2b.dev/agents/vercel-ai-sdk)
21. [AWS：InvokeAgentRuntime 调用方式与 OAuth 限制](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-invoke-agent.html)
22. [AWS：Runtime 入站/出站认证与认证类型选择](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-oauth.html)
23. [AWS：JWT authorizer 配置与 claims 校验](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/inbound-jwt-authorizer.html)
24. [AWS：Runtime 与 Endpoint 的资源策略授权](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/resource-based-policies.html)
25. [AWS：Runtime 认证、会话与权限边界](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-security-best-practices.html)
26. [AWS：InvokeAgentRuntime 与 InvokeAgentRuntimeForUser 权限](https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_InvokeAgentRuntime.html)

