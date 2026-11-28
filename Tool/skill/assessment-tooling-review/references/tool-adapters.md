# 本仓库原版工具衔接

本页根据目标仓库当前源码只读核对，未启动服务。源码存在是 DISCOVERED；当前宿主 tools/list、权限、依赖和测试结果才决定 READY。本文不改 MCP、配置或安装器。

## 已存在的本地后端

- [seep MCP 源码](../../../mcp/seep_mcp_server.py)：`seep_web_toolbox()` 返回 ffmpeg/ffprobe/nuclei/ffuf/whatweb/node 的路径；`seep_status(verify=False)` 仍会查询 Java/radare2 版本，不是纯静态函数，不在无执行约束下调用。
- [ReverseLabToolsMCP 源码](../../../mcp/Tool/reverselab/tools/skills/mcp/ReverseLabToolsMCP/reverse_lab_tools_mcp.py)：`toolbox_list()` 枚举 allowlist，`toolbox_version(tool_id, timeout=30)` 执行版本查询；`burp_status()` 查看 Burp/proxy 状态；`hash_file(path)` 用本地文件；`python_re_tool_status()` 查 Python 库。
- [Playwright MCP 包](../../../mcp/Tool/safe/playwright-mcp/package.json)：`@playwright/mcp` 是原版浏览器后端，实际 tool 名称取当前会话；浏览器与 Node 依赖单独核验。

服务标识可能随宿主前缀变化，不把源码 Python 函数名直接当当前 MCP 注册名；先匹配 schema 再调用。旧配置内 `tools/skills/mcp/...` 依赖服务器工作目录，不能从仓库任意位置直接启动。本迁移没有启动服务器。

## 工作流适配表

| 任务 | 可选原版接口 | 使用条件/结果 |
|---|---|---|
| 工具状态 | seep_web_toolbox / toolbox_list / burp_status | 不自动安装或启动 GUI；proxy 检测可能访问本地端口 |
| 单请求对照 | curl / 当前 Burp、Reqable schema | 精确请求与目标，完整业务断言 |
| HTTP 变体矩阵 | seep_http_replay | 会发送多个请求，须先读实际 http-replay.ps1，预算覆盖所有变体；rate_test=0 只关闭额外频率试验 |
| 良性进程/文件观测 | procmon_start_capture / procmon_export_csv | 已批准终端及采集窗口，先核 filters、输出目录、权限；支持 csv 后端才称已导出 |
| 规则草稿 | make_sigma_stub / make_yara_stub | 生成到受控用户输出目录，仅草案，后续必须字段映射与正负回放 |
| 文件摘要 | hash_file / 本域取证脚本 | 只读工作副本，输入摘要随证据传递 |
| 浏览器 QA | 原版 Playwright MCP / 已有 playwright | 隔离测试 context，使用实际快照引用 |

`seep_http_replay` 的现有参数有 url/curl/referer/user_agent/cookie/headers/method/body/content_type/rate_test/out_dir，但没有单次变体选择和全局请求上限。单变量验证优先 curl 或当前代理接口；不要凭空添加 unsupported 的 max_requests。接口的 header 矩阵输出是候选差异，不是权限问题的已确认结论。

`seep_gen_security_report` 会写服务器任务目录，且默认正文含未实测的缺陷/PoC 声明。证据报告入口使用本地实质内容，不能空参数调用该生成器或把默认成功描述当证据。原版全自动 CTF/样本工作流不是本次领域技能的默认下游。

## 外部可选后端

Nuclei、Nmap、Semgrep、CodeQL、kubectl、云 CLI、Volatility、Sigma 转换器、Xquik、PortSwigger 官方 MCP 与 Reqable 都可缺失。旧 pentestMCP/FuzzingLabs 后端仅当已有实际注册才接入，不声称本仓库自带通用 pentest server。本次核对未发现可依赖的 `Tool/mcp/servers/pentest_server.py`。

工具状态输出最少含 `capability / backend / discovered_path_or_server / version / prerequisites / tested_operation / state / affected_steps`。如版本已知但无模板写 DEGRADED；离线质量分析可以继续，在线扫描标 not_tested。
