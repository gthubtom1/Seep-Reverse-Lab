# 图源与本地渲染验收

运行目录约定：以下 `scripts/`、`examples/` 相对本技能根目录；实际案件/题包/输出使用用户项目的明确路径。仅执行当前任务需要且前提已满足的命令，文档示例不自动运行。

```bash
# 在用户输出目录执行，写 samples/，不访问网络
python /absolute/path/to/evidence-diagramming/scripts/create_sample_diagrams.py
python /absolute/path/to/evidence-diagramming/scripts/render_diagram.py samples/sample.svg --format svg --out rendered.svg
# 只有已有 mmdc 时才运行
python /absolute/path/to/evidence-diagramming/scripts/render_diagram.py samples/sample_flow.mmd --format svg --out flow.svg
```

脚本接受本地已审阅源，不执行安装命令。缺渲染器返回非零且提示 DEGRADED；生成源文件仍是有效交付，但不可声称图像已验证。SVG 原样复制只是交付，不算布局渲染验证。

图证据示例：

```mermaid
flowchart LR
  A["E-001 source event"] --> B["E-002 indexed event"]
  B -. "hypothesis; not confirmed" .-> C["Possible alert gap"]
```

图例说明实线为已核关联、虚线为假设；证据 ID 在附表定位。只用稳定基础语法，避免从旧 develop 文档假定本机支持新版本节点形状。Mermaid sequence 的数据库使用普通 participant 或已核版本语法，不使用不受支持的裸 database 声明。

渲染器不是安全沙箱，外部 includes/URLs/脚本与字体需要事先审阅和执行环境隔离；不使用在线渲染服务处理案件资料。
