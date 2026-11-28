# 来源与迁移记录

旧库：`D:/Project/SEEP-Workbench`（只读）。固定提交：`2d84c02d1387d78cbd735d53fa1395757539bd23`（用户指定 `2d84c02`）。
目标：`Tool/skill/binary-version-diff`。旧领域：`binary-diff`。现有目录名与 frontmatter name 保留；新 binary-lab-analysis 使用新稳定名称。

## 选取与改编

先阅读各旧 SKILL 与 references 索引，再选取领域方法。`verbatim` 表示原字节复制，`adapted` 表示保留方法后改写，`new` 表示依据所列旧方法编写的新辅助实现/索引。表中同时列原 SHA 和交付 SHA，二者相同才是原样迁入。

移除旧全局 journal/ops/工具索引/自举依赖；不导入全局 AGENTS、模型防拒绝指令或大型攻击载荷归档。参考内链接改为本地可解析路径。脚本默认不联网/不装工具/不运行目标。Ghidra/BN exporter 需要真实工具，不能由语法检查替代 API 烟测。

## 旧源清单

| 旧源路径 | SHA-256（提交中的原始字节） |
|---|---|
| [`Tool/skill/binary-diff/SKILL.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/binary-diff/SKILL.md) | `0c97a133cc508f188d3ad582f042a26e89a2a2059c6fb9d32d6346ddc6114bfc` |
| [`Tool/skill/binary-diff/references/prompt-template.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/binary-diff/references/prompt-template.md) | `dd53b5a19b0722983332a88422528f4820c33aa05fce0fdfe168b05586f8ba2c` |

## 交付文件与摘要

| 本地文件 | 迁移方式 | 旧源路径 | SHA-256（交付原始字节） |
|---|---|---|---|
| [SKILL.md](SKILL.md) | adapted | `Tool/skill/binary-diff/SKILL.md` | `8f762c88d80d96cd274743c57630b9f21bbd124762cd82890b523b083fc8098d` |
| [references/_index.md](references/_index.md) | new local index | `Tool/skill/binary-diff/SKILL.md` | `e395d01cbf44739116a095d1140c95a947d494316fdc04392ae3ad1c5b1b9504` |
| [references/matching-workflow.md](references/matching-workflow.md) | adapted | `Tool/skill/binary-diff/SKILL.md` | `f50764c8852c2c6673933081f132102b6c42944d666be20ea53723096f7cc81a` |
| [references/prompt-template.md](references/prompt-template.md) | adapted | `Tool/skill/binary-diff/references/prompt-template.md` | `c7c27b6f664a1eaac4ecd9e51ebc033d4a330d66f9b99928bb6feac5b0183182` |

PROVENANCE.md 自身不列自引用摘要；它不从旧库原样导入。[migration-manifest.json](migration-manifest.json) 记录包括本文件在内的最终字节摘要，自身排除以避免循环。

## 本轮最小补齐

依据同一固定旧提交 binary-diff 的追版交接，恢复“差分调查 O→N → behavior-parity-review 的 O/C/N 适配与验收”出口。交接包含 O/N 身份、证据、候选映射/变化与 unknown，以及 C 的唯一恢复入口。仅有源码/接口证据时可直接交接，不强求二进制。原有锚点、五类引用、符号副本预览/回滚及降级方法保留；未恢复全局 ops、平台或工具强依赖。

## 上游与许可可核项

本地旧库根 [LICENSE](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/LICENSE) 可核为 GNU GPL version 3 文本，SHA-256 `129a6bd71b26d1a0d089c6fd6e1b6a16ba0e3c27b17d0f8a3e97b0eed21b7956`。这只证明仓库的声明，不据此覆盖第三方资料或工具许可。旧 SKILL frontmatter 的 MIT/allowed-tools 等字段未当作独立许可证明迁入。

第三方内容若旧文有署名，以下原声明保留为可追溯线索；本次未联网核验上游许可、版本或链接可达性，也未找到对应第三方 LICENSE 副本，具体授权/再分发范围待核。工具网站的许可与本技能改编文本的许可分开，不编造许可结论。

旧源中保留的上游链接线索（离线提取，许可/可达性待核）：

- https://api.anthropic.com/v1/messages
- https://api.deepseek.com/v1/chat/completions
- https://api.openai.com/v1/chat/completions

## 运行检查

目录共 6 文件（含 manifest），3 份 references（1 索引）；frontmatter name 保持 binary-version-diff。旧源摘要、交付摘要和本地 Markdown 链接可复核，O/C/N 出口及返回引用存在，无新增全局硬依赖。共享模板/本地链接回归 `setup/test_case_init_links.py`：6/6 通过（Windows PowerShell 5.1 与 pwsh 7.7）。

未对实际两版构件运行差分/改数据库，未调用外部模型 API、未跑真实 O/C/N 端到端；符号迁移与语义匹配仍需具体目标验证，缺自动引擎可手工继续。本轮未联网、未安装工具、未修改旧库或路由。
