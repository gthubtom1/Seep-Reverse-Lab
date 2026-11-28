# red-team-exercise-review 来源与变更记录

- 旧源：`D:/Project/SEEP-Workbench`，只读。
- 固定提交：`2d84c02d1387d78cbd735d53fa1395757539bd23`；旧目录：`Tool/skill/attack-chain/`。
- 目标目录名与 SKILL frontmatter `name` 保留。SKILL 为领域工作流改写，索引按需路由；保留适用实质资料，修复缺失路径并编写执行衔接，未把旧工具表当安装状态。
- `imported` 为字节相同，`adapted` 为节选/内容或路径修订，`integration` 为根据旧入口补写衔接，`new` 为本次新增。来源哈希以固定提交原始 blob 字节计算，目标哈希以落盘字节计算，不混用。
- 没有复制完整旧系统、全量 payload、自动安装器或其他领域目录。工具与业务的真实集成在本次均未实跑；本地检查与外部待核分开记录。

## 许可与归属

旧提交根 `LICENSE` 已在本地读取，文本为 GNU GPL Version 3，SHA-256 `129a6bd71b26d1a0d089c6fd6e1b6a16ba0e3c27b17d0f8a3e97b0eed21b7956`，与目标 [根 LICENSE](../../../LICENSE) 摘要一致。源项目自有材料沿用该文本；未据此覆盖各文件原有第三方许可声明。许可证原文入口：https://www.gnu.org/licenses/gpl-3.0.html 。

第三方头中出现的许可仅作为已有声明保留；本次未联网核查上游 LICENSE、作者权利链或固定上游 URL 当前有效性。没有单文件许可证/明确声明的第三方资料记为**待核**；链接是可复核定位，不声称已在线验证许可兼容。新增衔接与辅助代码遵循本仓库根 LICENSE，保留旧材料的署名与适用例外。

## 旧源原始文件 SHA-256

包含实际阅读/借鉴的旧入口、参考索引、资料与脚本；未迁入的 consulted 脚本不代表已作为依赖引入。

| 固定提交内路径 | 原始 SHA-256 |
|---|---|
| `Tool/skill/attack-chain/SKILL.md` | `01501cfe009c2ca2ac7a2520639a9d4f06ebb1d6080698ddd07aeda6c27dfc0e` |
| `Tool/skill/attack-chain/references/_index.md` | `59d7d3de994b61d2326d195e799a7cb87d3928c77aa224a6a156d5e5363168e4` |
| `Tool/skill/attack-chain/references/defensive-detection-coverage-map.md` | `4f5a81664a4146494b0ba804b279c04a80e8fba8a2f63710b37f3a964f076a0c` |
| `Tool/skill/attack-chain/references/defensive-event-logging-acceptance.md` | `e79a0ee989e48bb6adbe0f5b84570867868595b8ad459643104be933af9d8f04` |
| `Tool/skill/attack-chain/references/defensive-incident-evidence-timeline.md` | `b60de4fd8d1f309ea8df1c948cbbeaecf9fe76e6e54539764723cc5f5e93667f` |
| `Tool/skill/attack-chain/references/defensive-incident-response-checkpoints.md` | `cfbf7ac639bf1e4eb41683a913c3c1a8d24554e0b33d8a89eec58d45028f6896` |

## 迁移文件与修改方式

| 本域文件 | 方式 | 来源 | 当前 SHA-256 |
|---|---|---|---|
| [evidence/migration-check-results.json](evidence/migration-check-results.json) | new | `本次新增` | `4a2bcb9fa74b8987fa38aa5d7809bd2a82be57c4130ed10d90ba7586ae47122c` |
| [references/_index.md](references/_index.md) | new | `本次新增` | `c3acb22a2e69e2b9f8e45858b5241ae7bb343e3e6f877443b87b7380090fc62f` |
| [references/defensive-detection-coverage-map.md](references/defensive-detection-coverage-map.md) | imported | `Tool/skill/attack-chain/references/defensive-detection-coverage-map.md` | `4f5a81664a4146494b0ba804b279c04a80e8fba8a2f63710b37f3a964f076a0c` |
| [references/defensive-event-logging-acceptance.md](references/defensive-event-logging-acceptance.md) | imported | `Tool/skill/attack-chain/references/defensive-event-logging-acceptance.md` | `e79a0ee989e48bb6adbe0f5b84570867868595b8ad459643104be933af9d8f04` |
| [references/defensive-incident-evidence-timeline.md](references/defensive-incident-evidence-timeline.md) | imported | `Tool/skill/attack-chain/references/defensive-incident-evidence-timeline.md` | `b60de4fd8d1f309ea8df1c948cbbeaecf9fe76e6e54539764723cc5f5e93667f` |
| [references/defensive-incident-response-checkpoints.md](references/defensive-incident-response-checkpoints.md) | imported | `Tool/skill/attack-chain/references/defensive-incident-response-checkpoints.md` | `cfbf7ac639bf1e4eb41683a913c3c1a8d24554e0b33d8a89eec58d45028f6896` |
| [references/execution.md](references/execution.md) | integration | `Tool/skill/attack-chain/SKILL.md` | `3d15a1c957e22e67255aba1d926b075782ab91fc93bfbd4b98f8e68efb113344` |
| [references/migration-validation.md](references/migration-validation.md) | new | `本次新增` | `ccdd8111a715ddcde6c4ead4747ce55bbb5e1a78c1abc6be55bf8358fc0727d8` |
| [SKILL.md](SKILL.md) | adapted | `Tool/skill/attack-chain/SKILL.md` | `347a9e9a2505e9c2f9391b6e36fdbc62ef9a62d155c265b8ad1370953db8ad09` |

## 可复核的上游/规范定位

下列从旧文件及本次衔接的引用提取；本次没有联网，历史示例/外部文档不构成依赖可用或许可授权的证明。上游没有本地许可证据时状态为待核。

- <http://169.254.169.254/latest/meta-data/iam/security-credentials/> — 定位待在线复核；该页许可未单独核实。
- <https://attack.mitre.org/datacomponents/> — 定位待在线复核；该页许可未单独核实。
- <https://attack.mitre.org/detectionstrategies/> — 定位待在线复核；该页许可未单独核实。
- <https://csrc.nist.gov/pubs/sp/800/61/r3/final> — 定位待在线复核；该页许可未单独核实。
- <https://learn.microsoft.com/en-us/azure/sentinel/investigate-incidents> — 定位待在线复核；该页许可未单独核实。
- <https://www.cisa.gov/resources-tools/resources/best-practices-event-logging-and-threat-detection> — 定位待在线复核；该页许可未单独核实。

## 清单说明

[migration-manifest.json](migration-manifest.json) 收录本域所有内容文件及本 PROVENANCE 的落盘摘要，清单本身不自哈希。跨域总验证结果 integrity-results.json 不入本域摘要清单，避免结果包含自身摘要的循环。旧来源固定提交的可复核性不依赖临时构建目录。
