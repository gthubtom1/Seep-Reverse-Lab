# 工具探测、MCP 与有界实施

运行目录约定：以下 `scripts/`、`examples/` 相对本技能根目录；实际案件/题包/输出使用用户项目的明确路径。仅执行当前任务需要且前提已满足的命令，文档示例不自动运行。

本目录脚本/示例不安装工具。先在当前宿主查看已暴露 MCP 工具，记录 server、工具名和 schema；不能按旧版“78 工具”等数量推定功能。原版可选后端来源：PortSwigger 官方 MCP、Reqable、pentestMCP 或 FuzzingLabs，均须实际注册和健康检查。仓库源码存在不是服务已启动。

```bash
# 只查帮助/版本，不访问目标；仅对探测到的工具执行
nmap --version
nuclei -version
curl --version
# 使用本地已审阅模板做语法检查，关闭更新检查
nuclei -validate -t ./approved-check.yaml -duc
```

在线实施示例只适用于任务卡已明确批准的回环实验服务，执行前核本地帮助和目标归属：

```bash
nmap -sT -sV --version-light -p 8080 --max-retries 1 --host-timeout 30s -oX service.xml 127.0.0.1
curl --max-time 10 --max-redirs 0 --output response.txt --dump-header headers.txt http://127.0.0.1:8080/health
```

`-sV` 会发协议探针，不是被动检查；OT 不继承这个默认例子。Nuclei 只有模板已选定、审阅过请求/重试/OOB/代码操作、且总预算足够时才接入在线步骤；排除 dos 标签不能证明模板无副作用。

Burp/Reqable 流程：读取范围内已捕获请求 → 选择一条 → 脱敏副本 → 单变量修改 → 在预算内重放 → 比较真实业务结果。scope/privacy 由实际后端决定，旧扩展 unsupported 的开关不算边界保障。代理、CA、handler 的设置变化由现有会话授权约束，结束复位并保留日志。

失败分类：工具未找到=DEGRADED；schema 不匹配=unsupported；超时=未完成；模板匹配=candidate；人工业务对照闭合才 validated。

原版 MCP 的实际函数、参数和覆盖限制见 [工具衔接](../../assessment-tooling-review/references/tool-adapters.md)。仅使用当前宿主已注册且 schema 一致的能力。
