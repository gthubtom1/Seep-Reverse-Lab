# 报告证据衔接与可复现样例

运行目录约定：以下 `scripts/`、`examples/` 相对本技能根目录；实际案件/题包/输出使用用户项目的明确路径。仅执行当前任务需要且前提已满足的命令，文档示例不自动运行。

报告至少回答：目标是什么、实际做了什么、观察到什么、哪些结论可支持、修复和复测如何验收。正文按受众压缩，证据索引保留精确命令/版本/原件定位。

```markdown
### F-001
- title: Test fixture denies cross-tenant read
- severity: info
- status: validated
- evidence_ids: [E-001, E-002]
- confidence: high
- location: test API build abc123
- impact: applies only to the exercised read endpoint
- remediation: retain policy regression

### P-001
- path_type: callflow
- steps: synthetic identity -> policy decision -> denied response (E-001) -> unchanged fixture (E-002)
```

`validated` 需真实验证；示例是格式，不可当作已有成果。Evidence 所需字段和 scope/workitem 格式见 [本地案件契约](../../case-evidence-review/references/case-format.md)。脚本不会验证事实独立性，人工检查两个证据是否只是同一输出的两种截图。

通用文档按“快速开始→输入与配置→使用→失败处理→架构”渐进展开。报告的图表使用 evidence-diagramming，写出虚线/实线语义及未知关系，不用漂亮图替代证据。

交接时只在用户项目目录保存报告，将审阅输出放在 report/ 外或明确独立子目录，避免重复报告字段污染引用计数。敏感副本与公开副本分别计算摘要。

原版 MCP 的实际函数、参数和覆盖限制见 [工具衔接](../../assessment-tooling-review/references/tool-adapters.md)。仅使用当前宿主已注册且 schema 一致的能力。
