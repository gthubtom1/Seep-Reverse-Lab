# 采集实施衔接、质量与断点

运行目录约定：以下 `scripts/`、`examples/` 相对本技能根目录；实际案件/题包/输出使用用户项目的明确路径。仅执行当前任务需要且前提已满足的命令，文档示例不自动运行。

```bash
python scripts/collection_quality.py examples/records.jsonl --required id title --key id
```

脚本只读本地 JSONL，逐行报告坏 JSON/非对象/缺字段/重复键/结构分布并给非零退出码，不静默丢弃错误。去重保留原记录和冲突审计；同主键不同内容是更新或冲突，不能简单丢弃。内容 hash 去重需按业务定义字段集合，不按前几个字符判等。

真实采集可用现有浏览器/MCP 或用户项目中的 HTTP client 实施；任务卡先确定精确 origin/path、允许字段、timeout、max_bytes、max_pages、QPS、retry_budget。不要因重定向而越出允许域，403/挑战停止该来源，429 按 Retry-After 和剩余预算退避。没有明确允许的频控就不做 QPS 拐点施压。

```python
# 供现有采集器集成的提交顺序；append_records 和 checkpoint 由项目实现
# 1. parse and validate response
# 2. append_records(rows) + durable flush
# 3. checkpoint(next_cursor, completed_keys)
# 崩溃后重新读上页，以稳定键幂等入库；不能先推进 cursor 再写数据
```

字体映射以字体二进制摘要+unicode-range 为键；cmap/glyph 名称不自动给出真实字，轮廓相似也是候选。先检查字体加载失败/回退，按标注对照确认后才转换文本，未确认字保留原码点。

质量验收同时记录来源/时间/请求数/有效记录数/坏行/完整率/类型结构/主键冲突/状态码分布。结构漂移不能仅以众数掩盖少数新结构。离线脚本不提供在线采集成功率，需从采集日志另外统计。

原版 MCP 的实际函数、参数和覆盖限制见 [工具衔接](../../assessment-tooling-review/references/tool-adapters.md)。仅使用当前宿主已注册且 schema 一致的能力。
