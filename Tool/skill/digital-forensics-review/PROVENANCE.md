# digital-forensics-review 来源与变更记录

- 旧源：`D:/Project/SEEP-Workbench`，只读。
- 固定提交：`2d84c02d1387d78cbd735d53fa1395757539bd23`；旧目录：`Tool/skill/digital-forensics/`。
- 目标目录名与 SKILL frontmatter `name` 保留。SKILL 为领域工作流改写，索引按需路由；保留适用实质资料，修复缺失路径并编写执行衔接，未把旧工具表当安装状态。
- `imported` 为字节相同，`adapted` 为节选/内容或路径修订，`integration` 为根据旧入口补写衔接，`new` 为本次新增。来源哈希以固定提交原始 blob 字节计算，目标哈希以落盘字节计算，不混用。
- 没有复制完整旧系统、全量 payload、自动安装器或其他领域目录。工具与业务的真实集成在本次均未实跑；本地检查与外部待核分开记录。

## 许可与归属

旧提交根 `LICENSE` 已在本地读取，文本为 GNU GPL Version 3，SHA-256 `129a6bd71b26d1a0d089c6fd6e1b6a16ba0e3c27b17d0f8a3e97b0eed21b7956`，与目标 [根 LICENSE](../../../LICENSE) 摘要一致。源项目自有材料沿用该文本；未据此覆盖各文件原有第三方许可声明。许可证原文入口：https://www.gnu.org/licenses/gpl-3.0.html 。

第三方头中出现的许可仅作为已有声明保留；本次未联网核查上游 LICENSE、作者权利链或固定上游 URL 当前有效性。没有单文件许可证/明确声明的第三方资料记为**待核**；链接是可复核定位，不声称已在线验证许可兼容。新增衔接与辅助代码遵循本仓库根 LICENSE，保留旧材料的署名与适用例外。

### 旧文件署名声明（本地可核）

> Attribution: distilled from yaklang/hack-skills @ 6fbf0bc8d5c71830d62543a308d8744606c43d7c (MIT License). Reorganized for NEW-SEP reference use; original methodology retained.

对应上游：https://github.com/yaklang/hack-skills/tree/6fbf0bc8d5c71830d62543a308d8744606c43d7c 。MIT 声明来自旧头；许可证正文待核。

## 旧源原始文件 SHA-256

包含实际阅读/借鉴的旧入口、参考索引、资料与脚本；未迁入的 consulted 脚本不代表已作为依赖引入。

| 固定提交内路径 | 原始 SHA-256 |
|---|---|
| `Tool/skill/digital-forensics/SKILL.md` | `b77f0aa0de92068ee0e85e2fc0d7d7039c568e58733de8b01553133419ca99e6` |
| `Tool/skill/digital-forensics/references/_index.md` | `e42d2c85288a506129e53667db159965bb07f56ee431b09a8748bdf8832a26ce` |
| `Tool/skill/digital-forensics/references/distilled-symbols-timeline.md` | `1df2fe4b5463d994a2cad77fa156fcfb7ee66498d49e6de9c1193d3c0491fcd1` |
| `Tool/skill/digital-forensics/references/forensics-triage.md` | `a426cc4c063b9a670c9f4bfb9391c9eaf5f3408c559aebcce57b6fc094afedc7` |
| `Tool/skill/digital-forensics/references/hackskills-memory-forensics-volatility-VOLATILITY_CHEATSHEET.md` | `708b9c1b28fca5e1509d11593f7116d7c80f97c5961cdaf4ccbe6d6b83e8dae0` |
| `Tool/skill/digital-forensics/references/hackskills-traffic-analysis-pcap.md` | `d3761d8f44df74ac9ad5d6556b366ea187d13e91675143cc52e2a93ec8a38c44` |

## 迁移文件与修改方式

| 本域文件 | 方式 | 来源 | 当前 SHA-256 |
|---|---|---|---|
| [references/_index.md](references/_index.md) | new | `本次新增` | `7596ef13216baa682e6494913cec77f551e92c281e76578841eaf3b8426c7ac6` |
| [references/distilled-symbols-timeline.md](references/distilled-symbols-timeline.md) | adapted | `Tool/skill/digital-forensics/references/distilled-symbols-timeline.md` | `23fb9d75d56a8fe4cd7e3c70faad5666186c5430c58366054715c3a4b6dbfefd` |
| [references/execution.md](references/execution.md) | integration | `Tool/skill/digital-forensics/SKILL.md` | `a555ff502a9dcb640d1a134f98012ae6aa47f7500e782582f233ab6f26779efb` |
| [references/forensics-triage.md](references/forensics-triage.md) | imported | `Tool/skill/digital-forensics/references/forensics-triage.md` | `a426cc4c063b9a670c9f4bfb9391c9eaf5f3408c559aebcce57b6fc094afedc7` |
| [references/hackskills-memory-forensics-volatility-VOLATILITY_CHEATSHEET.md](references/hackskills-memory-forensics-volatility-VOLATILITY_CHEATSHEET.md) | adapted | `Tool/skill/digital-forensics/references/hackskills-memory-forensics-volatility-VOLATILITY_CHEATSHEET.md` | `bfb5585985b6b5f674204fc9a539de1832071849e1107180d72f2a42766b5855` |
| [references/hackskills-traffic-analysis-pcap.md](references/hackskills-traffic-analysis-pcap.md) | adapted | `Tool/skill/digital-forensics/references/hackskills-traffic-analysis-pcap.md` | `e3322dcafbba16642e9706c888417e52a5d2e8991836cb864fe378a23f909103` |
| [scripts/hash_manifest.py](scripts/hash_manifest.py) | new | `本次新增` | `4369579970174642916baea02e3ec405ec6b682b70d84b0c397852e1b895d997` |
| [SKILL.md](SKILL.md) | adapted | `Tool/skill/digital-forensics/SKILL.md` | `b30651221b3347431357ca6c79f37be76d478f8dbb19a57385446ea28fdedd45` |

## 可复核的上游/规范定位

下列从旧文件及本次衔接的引用提取；本次没有联网，历史示例/外部文档不构成依赖可用或许可授权的证明。上游没有本地许可证据时状态为待核。

- <https://github.com/yaklang/hack-skills> — 定位待在线复核；该页许可未单独核实。
- <https://volatility3.readthedocs.io/en/latest/symbol-tables.html> — 定位待在线复核；该页许可未单独核实。
- <https://www.sleuthkit.org/sleuthkit/man/mactime.html> — 定位待在线复核；该页许可未单独核实。
- <https://www.wireshark.org/docs/man-pages/tshark.html> — 定位待在线复核；该页许可未单独核实。

## 清单说明

[migration-manifest.json](migration-manifest.json) 收录本域所有内容文件及本 PROVENANCE 的落盘摘要，清单本身不自哈希。跨域总验证结果 integrity-results.json 不入本域摘要清单，避免结果包含自身摘要的循环。旧来源固定提交的可复核性不依赖临时构建目录。
