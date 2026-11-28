# 只读分析配方与解析降级

运行目录约定：以下 `scripts/`、`examples/` 相对本技能根目录；实际案件/题包/输出使用用户项目的明确路径。仅执行当前任务需要且前提已满足的命令，文档示例不自动运行。

```bash
python scripts/hash_manifest.py ./exports/event.xml ./exports/capture.pcap
# 仅已有解析器、工作副本与本地符号时；先核版本帮助
vol --offline -f ./copies/memory.raw windows.info
vol --offline -f ./copies/memory.raw windows.pslist
# -n 禁止名称解析；只读离线抓包，不启动实时采集
tshark -n -r ./copies/capture.pcap -q -z io,phs
tshark -n -r ./copies/capture.pcap -Y 'dns' -T fields -e frame.number -e frame.time_epoch -e dns.qry.name
```

符号缺失、插件未安装或解析需求未满足写 DEGRADED；不能把失败输出作为“无进程”。在离线环境运行解析器也应隔离，避免恶意格式触发解析器缺陷；本迁移不运行真实镜像。

磁盘先确认镜像分片、分区表与扇区大小，再决定 fls 的扇区偏移；`-o` 不是字节偏移。mactime 时间显示选项先核版本，不机械叠加互斥选项。

时间线每行包含原时间/来源时区/语义/显示 UTC/偏差区间/设备/原记录 ID。pslist 与 psscan 差异可能是退出/覆盖，Amcache 记录不单独证明执行，PCAP 流缺帧不称完整重组。派生输出记录输入摘要、工具、命令、输出摘要及 offset/frame 范围。

原版 MCP 的实际函数、参数和覆盖限制见 [工具衔接](../../assessment-tooling-review/references/tool-adapters.md)。仅使用当前宿主已注册且 schema 一致的能力。
