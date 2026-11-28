# 来源与迁移记录

旧库：`D:/Project/SEEP-Workbench`（只读）。固定提交：`2d84c02d1387d78cbd735d53fa1395757539bd23`（用户指定 `2d84c02`）。
目标：`Tool/skill/offline-protocol-analysis`。旧领域：`protocol-reverse`。现有目录名与 frontmatter name 保留；新 binary-lab-analysis 使用新稳定名称。

## 选取与改编

先阅读各旧 SKILL 与 references 索引，再选取领域方法。`verbatim` 表示原字节复制，`adapted` 表示保留方法后改写，`new` 表示依据所列旧方法编写的新辅助实现/索引。表中同时列原 SHA 和交付 SHA，二者相同才是原样迁入。

移除旧全局 journal/ops/工具索引/自举依赖；不导入全局 AGENTS、模型防拒绝指令或大型攻击载荷归档。参考内链接改为本地可解析路径。脚本默认不联网/不装工具/不运行目标。Ghidra/BN exporter 需要真实工具，不能由语法检查替代 API 烟测。

## 旧源清单

| 旧源路径 | SHA-256（提交中的原始字节） |
|---|---|
| [`Tool/skill/protocol-reverse/SKILL.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/protocol-reverse/SKILL.md) | `2b0ceee9d47e38a6bdb6289afd7bf90901c90d1844c1f51c7fc7562ad59be355` |
| [`Tool/skill/protocol-reverse/references/high-difficulty-protocol-playbook.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/protocol-reverse/references/high-difficulty-protocol-playbook.md) | `50fdfc1017c82bc208076a1b20c45fb361b81367784761e7f1eeee07ae2b8a5f` |
| [`Tool/skill/protocol-reverse/references/kaitai-offline-substream-review.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/protocol-reverse/references/kaitai-offline-substream-review.md) | `6a0a11d6835b4cc432b92f9fa201a759704550537136ee3c0c9c39e99c1ed33e` |
| [`Tool/skill/protocol-reverse/references/protobuf-wire-evidence-table.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/protocol-reverse/references/protobuf-wire-evidence-table.md) | `09a3de40fe53bff1a4301b51de08e8175d3d4df17a4ba7c75cdba5507604c61f` |
| [`Tool/skill/protocol-reverse/references/protocol-workflow.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/protocol-reverse/references/protocol-workflow.md) | `f306d29c2121fbdad5ac12bd19c102f68337b4c0dda25daecc3c331abe63b2f6` |

## 交付文件与摘要

| 本地文件 | 迁移方式 | 旧源路径 | SHA-256（交付原始字节） |
|---|---|---|---|
| [SKILL.md](SKILL.md) | adapted | `Tool/skill/protocol-reverse/SKILL.md` | `8c028572c5504f46e71169c81505984b93ab522a79c5e80cd1c10b1c9b226419` |
| [references/_index.md](references/_index.md) | new local index | `Tool/skill/protocol-reverse/SKILL.md` | `fda36b048bf43c246a2c009d0235e305b9a299a9f69f9fea2b33ebde511014a7` |
| [references/high-difficulty-protocol-playbook.md](references/high-difficulty-protocol-playbook.md) | verbatim | `Tool/skill/protocol-reverse/references/high-difficulty-protocol-playbook.md` | `50fdfc1017c82bc208076a1b20c45fb361b81367784761e7f1eeee07ae2b8a5f` |
| [references/kaitai-offline-substream-review.md](references/kaitai-offline-substream-review.md) | verbatim | `Tool/skill/protocol-reverse/references/kaitai-offline-substream-review.md` | `6a0a11d6835b4cc432b92f9fa201a759704550537136ee3c0c9c39e99c1ed33e` |
| [references/protobuf-wire-evidence-table.md](references/protobuf-wire-evidence-table.md) | verbatim | `Tool/skill/protocol-reverse/references/protobuf-wire-evidence-table.md` | `09a3de40fe53bff1a4301b51de08e8175d3d4df17a4ba7c75cdba5507604c61f` |
| [references/protocol-workflow.md](references/protocol-workflow.md) | adapted | `Tool/skill/protocol-reverse/references/protocol-workflow.md` | `83a7e25e15b7f6143f8fe0929458d406b80fbbf4c14c97b4ecba67cd00a85008` |
| [scripts/parse_frames.py](scripts/parse_frames.py) | new implementation of legacy example | `Tool/skill/protocol-reverse/references/protocol-workflow.md` | `4ff63e608191c7440ddd3f52b1fc59b87ae8b07ca4bc43104d4f21380eeb1d1b` |

PROVENANCE.md 自身不列自引用摘要；它不从旧库原样导入。

## 上游与许可可核项

本地旧库根 [LICENSE](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/LICENSE) 可核为 GNU GPL version 3 文本，SHA-256 `129a6bd71b26d1a0d089c6fd6e1b6a16ba0e3c27b17d0f8a3e97b0eed21b7956`。这只证明仓库的声明，不据此覆盖第三方资料或工具许可。旧 SKILL frontmatter 的 MIT/allowed-tools 等字段未当作独立许可证明迁入。

第三方内容若旧文有署名，以下原声明保留为可追溯线索；本次未联网核验上游许可、版本或链接可达性，也未找到对应第三方 LICENSE 副本，具体授权/再分发范围待核。工具网站的许可与本技能改编文本的许可分开，不编造许可结论。

旧源中保留的上游链接线索（离线提取，许可/可达性待核）：

- https://github.com/kaitai-io/kaitai_struct_doc/blob/master/user_guide.adoc
- https://github.com/kaitai-io/kaitai_struct_formats/blob/master/serialization/google_protobuf.ksy
- https://github.com/protocolbuffers/protocolbuffers.github.io/blob/main/content/programming-guides/encoding.md
- https://github.com/protocolbuffers/protoscope/blob/main/README.md
- https://github.com/protocolbuffers/protoscope/blob/main/testdata/message-fields.pb.golden

## 运行检查

本次本地结构/链接/交付 SHA 检查通过，name 保持 offline-protocol-analysis；8 文件，含 5 份 references（1 索引）、1 个脚本。Python 编译与实际 CLI 烟测通过。

合成向量 `534545500002000000014f4b` 连续两帧，输出区间 [0,12)、[12,24)；截断正文、截断头、错误 magic、无效 hex 均按预期退出 1。共 5 个 CLI 场景。脚本无网络操作；真实协议、TCP 重组/解密与设备交互未执行。
