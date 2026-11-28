# 来源与迁移记录

旧库：`D:/Project/SEEP-Workbench`（只读）。固定提交：`2d84c02d1387d78cbd735d53fa1395757539bd23`（用户指定 `2d84c02`）。
目标：`Tool/skill/patch-remediation-review`。旧领域：`patch-diff-exploit`。现有目录名与 frontmatter name 保留；新 binary-lab-analysis 使用新稳定名称。

## 选取与改编

先阅读各旧 SKILL 与 references 索引，再选取领域方法。`verbatim` 表示原字节复制，`adapted` 表示保留方法后改写，`new` 表示依据所列旧方法编写的新辅助实现/索引。表中同时列原 SHA 和交付 SHA，二者相同才是原样迁入。

移除旧全局 journal/ops/工具索引/自举依赖；不导入全局 AGENTS、模型防拒绝指令或大型攻击载荷归档。参考内链接改为本地可解析路径。脚本默认不联网/不装工具/不运行目标。Ghidra/BN exporter 需要真实工具，不能由语法检查替代 API 烟测。

## 旧源清单

| 旧源路径 | SHA-256（提交中的原始字节） |
|---|---|
| [`Tool/skill/patch-diff-exploit/SKILL.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/patch-diff-exploit/SKILL.md) | `48d71b9d0d485ddd6b613d7527e05e154871840d065bd71ad58a942c8d9579b3` |
| [`Tool/skill/patch-diff-exploit/references/diff-tools-comparison.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/patch-diff-exploit/references/diff-tools-comparison.md) | `e72cbaa32d76283f5739238e3b66e7b143194b940f44be146ad7624c335ac0cd` |
| [`Tool/skill/patch-diff-exploit/references/root-cause-and-poc.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/patch-diff-exploit/references/root-cause-and-poc.md) | `9fee53c914412252e4a61c8183a0471c0451be062f984df559ee25af183ccf5a` |

## 交付文件与摘要

| 本地文件 | 迁移方式 | 旧源路径 | SHA-256（交付原始字节） |
|---|---|---|---|
| [SKILL.md](SKILL.md) | adapted | `Tool/skill/patch-diff-exploit/SKILL.md` | `a40285c59f453f80cf35fa690ae49cb548970689ccffbf8a240b08c3bf7a9d1b` |
| [references/_index.md](references/_index.md) | new local index | `Tool/skill/patch-diff-exploit/SKILL.md` | `09260f25f7cf94166b861f80b3597031e0d3150b5a9f7ad742fe666aa2b33d80` |
| [references/diff-tools-comparison.md](references/diff-tools-comparison.md) | adapted | `Tool/skill/patch-diff-exploit/references/diff-tools-comparison.md` | `bdbc193fe652e35f787b51cace105b6471a5faf2780740a610b8e7c8b6d154c6` |
| [references/root-cause-and-poc.md](references/root-cause-and-poc.md) | adapted | `Tool/skill/patch-diff-exploit/references/root-cause-and-poc.md` | `ac9a47fec80bccf6fb69d0333876d4eb09d19e3fc0d31b3524d8d024b1851498` |

PROVENANCE.md 自身不列自引用摘要；它不从旧库原样导入。

## 上游与许可可核项

本地旧库根 [LICENSE](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/LICENSE) 可核为 GNU GPL version 3 文本，SHA-256 `129a6bd71b26d1a0d089c6fd6e1b6a16ba0e3c27b17d0f8a3e97b0eed21b7956`。这只证明仓库的声明，不据此覆盖第三方资料或工具许可。旧 SKILL frontmatter 的 MIT/allowed-tools 等字段未当作独立许可证明迁入。

第三方内容若旧文有署名，以下原声明保留为可追溯线索；本次未联网核验上游许可、版本或链接可达性，也未找到对应第三方 LICENSE 副本，具体授权/再分发范围待核。工具网站的许可与本技能改编文本的许可分开，不编造许可结论。

旧源中保留的上游链接线索（离线提取，许可/可达性待核）：

- https://github.com/google/bindiff/releases
- https://github.com/google/bindiff/releases/latest/download/bindiff_8-amd64.deb
- https://github.com/joxeankoret/diaphora.git
- https://github.com/radareorg/radare2
- https://msdl.microsoft.com/download/symbols

## 运行检查

本次本地结构检查通过：frontmatter name 保持 patch-remediation-review，必需章节齐全，本地 Markdown 文件链接有效，全部交付文件 SHA-256 与本表一致，无旧全局硬依赖。目录共 5 文件（含 3 份 references，其中 1 份索引）。

未运行真实漏洞触发或补丁前后目标；根因/最小触发/修复回归保留完整方法，实际未执行项如实未验证。
