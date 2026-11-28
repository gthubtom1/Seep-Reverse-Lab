# 来源与迁移记录

旧库：`D:/Project/SEEP-Workbench`（只读）。固定提交：`2d84c02d1387d78cbd735d53fa1395757539bd23`（用户指定 `2d84c02`）。
目标：`Tool/skill/binary-ninja-export-review`。旧领域：`binary-ninja-reverse`。现有目录名与 frontmatter name 保留；新 binary-lab-analysis 使用新稳定名称。

## 选取与改编

先阅读各旧 SKILL 与 references 索引，再选取领域方法。`verbatim` 表示原字节复制，`adapted` 表示保留方法后改写，`new` 表示依据所列旧方法编写的新辅助实现/索引。表中同时列原 SHA 和交付 SHA，二者相同才是原样迁入。

移除旧全局 journal/ops/工具索引/自举依赖；不导入全局 AGENTS、模型防拒绝指令或大型攻击载荷归档。参考内链接改为本地可解析路径。脚本默认不联网/不装工具/不运行目标。Ghidra/BN exporter 需要真实工具，不能由语法检查替代 API 烟测。

## 旧源清单

| 旧源路径 | SHA-256（提交中的原始字节） |
|---|---|
| [`Tool/skill/binary-ninja-reverse/SKILL.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/binary-ninja-reverse/SKILL.md) | `5879f5c28976ee59c5d2f83f3722dcec744309c3db6f1d1478b0af91a242e125` |

## 交付文件与摘要

| 本地文件 | 迁移方式 | 旧源路径 | SHA-256（交付原始字节） |
|---|---|---|---|
| [SKILL.md](SKILL.md) | adapted | `Tool/skill/binary-ninja-reverse/SKILL.md` | `1fe1b06391f3fbd920c0291360316ef8425a5cae3bda87693e01539c26ca8131` |
| [references/_index.md](references/_index.md) | new local index | `Tool/skill/binary-ninja-reverse/SKILL.md` | `c88c255fcbbc07ff6a71a5c7b0498cc4cbd275eec0fb7c7bc81b88f94a3e599b` |
| [references/il-dataflow.md](references/il-dataflow.md) | adapted | `Tool/skill/binary-ninja-reverse/SKILL.md` | `5ca8d60cf05a306f753bf4b65f3298528dac80ecf07ece2271084699b2f95627` |
| [references/python-api-workflow.md](references/python-api-workflow.md) | adapted | `Tool/skill/binary-ninja-reverse/SKILL.md` | `c2b84f9a13d9c700093de15507926ab624467b95b7ba2ed8ac18f7f9f2ade8d0` |
| [scripts/export_functions.py](scripts/export_functions.py) | new SDK exporter; runtime unverified | `Tool/skill/binary-ninja-reverse/SKILL.md` | `2b12a7481156a70676c7d439e3ce99ae200c253d9630e88d666fb63ac21a4b62` |

PROVENANCE.md 自身不列自引用摘要；它不从旧库原样导入。

## 上游与许可可核项

本地旧库根 [LICENSE](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/LICENSE) 可核为 GNU GPL version 3 文本，SHA-256 `129a6bd71b26d1a0d089c6fd6e1b6a16ba0e3c27b17d0f8a3e97b0eed21b7956`。这只证明仓库的声明，不据此覆盖第三方资料或工具许可。旧 SKILL frontmatter 的 MIT/allowed-tools 等字段未当作独立许可证明迁入。

第三方内容若旧文有署名，以下原声明保留为可追溯线索；本次未联网核验上游许可、版本或链接可达性，也未找到对应第三方 LICENSE 副本，具体授权/再分发范围待核。工具网站的许可与本技能改编文本的许可分开，不编造许可结论。

旧源中保留的上游链接线索（离线提取，许可/可达性待核）：

- https://github.com/fosdickio/binary_ninja_mcp

## 运行检查

本次本地结构/链接/交付 SHA 检查通过，name 保持 binary-ninja-export-review；6 文件，含 3 份 references（1 索引）、1 个脚本。Python 语法和 `--help` 通过。

本机 binaryninja SDK 不可导入；实际 CLI 返回退出 2 和 `DEGRADED: binaryninja SDK not importable; no analysis performed`，未创建输出文件。真实 GUI、API、headless 导出与 MCP 均未执行；未用 mock 冒充 SDK 验收。
