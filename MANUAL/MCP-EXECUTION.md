# MCP 长任务执行与部署验收

## 修复所在层

Seep 的 38 个工具统一通过 `Tool/mcp/seep_mcp_server.py` 的 `_tool()` 注册。保留原工具名、参数 schema 与同步 Python 调用 API；MCP 注册的是异步执行包装器，业务函数在工作线程执行，避免长时间阻塞协议事件循环。

- 每 10 秒发送一次 MCP progress，报告实际已经运行的秒数，不虚构完成百分比。客户端会在收到有效进度时重置等待期限。
- 整个 MCP 工具请求另有 3900 秒硬上限；各子进程保留原来的独立超时。收到进度不意味着业务在前进，也不意味着结果成功，硬上限仍会生效。
- 用户取消、会话终止或请求硬超时会设置请求隔离的停止事件。子进程轮询该事件，Windows 用 taskkill /T、POSIX 用独立进程组清理。后续步骤检查停止事件，不再派生新进程。
- 进程 stdout/stderr 仍被收集，不写入 MCP stdout；子进程继续显式使用 DEVNULL stdin。Web 脚本与其他命令共用同一进程执行器。
- 返回以 `[ERROR` 开头的结果时，MCP 包装器把它标记为工具错误。外部命令失败、超时和取消在结果过滤前抛出具体异常，避免变成“无匹配”；保留退出码与 stdout/stderr，面向模型的诊断限制长度。r2/rabin2 打印 ERROR/FATAL 即使退出码为 0 也报错；原始地址不属于已识别函数时保留原有 pd 回退。
- 状态汇总与目标分析分开处理：可选 Java/r2 版本或 ADB 设备探测失败记录组件错误，继续返回其他组件；目标分析失败仍作为工具错误。原 r2 函数查询参数与每次执行 aaa 的行为保持，不添加默认缓存或新的调度机制。

线程取消是协作式的：包装器不能强制终止任意正在运行的纯 Python 函数；这里对外部工具子进程有停止轮询与清理。脱离普通进程树的外部程序/系统服务也不能视为已被证明可清理。失败不自动重放，避免重复写文件或执行外部操作。

## 跨电脑配置

Windows 与 Bash 都通过 `setup/mcp-merge.py` 读取同一 `Tool/mcp/mcp.json.template`，不再分别维护 Seep 配置。

默认 Seep `timeout: 120`，单位为秒：原生 Pi 直接读取，pi-mcp-extension 会转换为毫秒。配合每 10 秒有效进度通知，任务不再受默认 30 秒静默窗口限制。不是把所有任务最多运行时间限制为 120 秒。

已有的 js-reverse、Playwright 和其他第三方服务条目原样保留，仅缺失时补默认条目。

更新保留用户显式的 `timeout`、`requestTimeoutMs`、额外环境变量和字段。用户若同时设置两种字段，原生 Pi 使用 timeout，替换扩展优先 requestTimeoutMs。安装验收检查两种实现的有效预算都大于进度间隔；过短或无效的自定义值保留并明确报错，不静默覆盖。

DSH 不假设具备相同的进度续期机制；插件和两个配置生成器把 Seep 调用预算同步到 3960000 毫秒（66 分钟），留在服务端 65 分钟硬上限之外。js-reverse 等其他服务的既有策略不擅自修改。

不支持 progress 续期的其他客户端需要自行设置覆盖任务硬上限的等待预算（例如 3960 秒），否则仍可能触发该客户端自己的期限。第三方 MCP 服务不使用 Seep 的服务端包装器，应按各自协议、任务时长和取消行为单独验证，不能用 Seep 的验收结果宣称所有外部 MCP 已修复。

## 常驻验收

安装器和 Windows/Bash 官方 verify 都执行：

1. 配置 eager/direct、有效 toolExposure、initialize/tools/list 握手。
2. 显式长任务等待策略检查（`probe-mcp.py --require-execution-policy`）。
3. `test_execution_lifecycle.py`：全部 38 个工具注册、PE schema 不变、真实进度、硬上限、子进程超时、取消和后代清理。

首次部署正常走安装入口即可获得上述配置和检查；更新再次使用同一合并逻辑。现有运行中的 MCP 进程必须重启或重连才加载新服务端代码。

发布验收还运行两种真实 Pi 客户端。命令如下，SDK 与扩展路径使用实际安装位置：

```bash
node packages/seep-lab/test/pi-mcp-live-smoke.mjs <pi-sdk-root> <mcp.json> --long-tools
node packages/seep-lab/test/pi-mcp-live-smoke.mjs <pi-sdk-root> <mcp.json> <pi-mcp-extension/src/index.ts> --long-tools
```

`--long-tools` 在临时 profile 使用独立 fixture 服务，给实际客户端设定 2 秒等待窗口，测试子进程运行 35 秒；进度每 0.3 秒发出，从而验证续期，而非仅提高等待时间。另测试子进程超时、主动取消、后续调用恢复。fixture 不加入生产工具清单，生产仍为 38 个工具。测试无远程模型，也不分析用户软件。

这些测试证明协议和执行生命周期，不证明任意目标软件一定能分析成功，也不证明模型会自主读取专业技能。实际模型执行需要用会话日志单独验收。

## 定位失败

先区分 initialize 失败、tools/call 等待超时、服务端子进程超时及用户取消。记录实际客户端、配置单位、有效等待值、进度、工具用时和返回错误。若客户端报超时但服务 ready，不应直接认定连接从未建立；也不应无条件重跑可能产生副作用的操作。
