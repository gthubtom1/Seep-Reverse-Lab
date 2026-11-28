# data-collection-review 来源与变更记录

- 旧源：`D:/Project/SEEP-Workbench`，只读。
- 固定提交：`2d84c02d1387d78cbd735d53fa1395757539bd23`；旧目录：`Tool/skill/crawler/`。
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
| `Tool/skill/crawler/SKILL.md` | `6a1b797f2030efa6dd2c83554f39699c3f908af374f0ecd413e13f3294effcb8` |
| `Tool/skill/crawler/references/01-anti-crawl-layers.md` | `58b0dd8a28af64911b6dd3deb8d6b6c058f4440110fa7e305b994174c03b067b` |
| `Tool/skill/crawler/references/02-font-anti-crawler.md` | `e5a851136fa3f095d5e9c2ae4544471a8e2cd3fcf1724856bd5b2cd0dc19f63b` |
| `Tool/skill/crawler/references/04-collection-engineering.md` | `d2d1044eb4b3784444effee096fa684dfcde4f34613257f2c0ce2df89576862e` |
| `Tool/skill/crawler/references/05-drift-and-regression.md` | `d81ffe51b4e074230a9841d1d44353622b09064f8641ffb4b648debe25299b67` |
| `Tool/skill/crawler/references/_index.md` | `原提交不存在；未伪造摘要，本地索引新编` |
| `Tool/skill/crawler/scripts/_common.py` | `60e18659954c0963ca81de55ce9ad4fb2774f0d5c44fb2ac0952e7314d427704` |
| `Tool/skill/crawler/scripts/dedup.py` | `8ce1cc5b1eacbb26db7df5785f7c4153b1e7d7f2e9ded17da336617e8bc48529` |
| `Tool/skill/crawler/scripts/field_audit.py` | `b6a92ec81fd529c65efab71713356e0dc6653ab23607200f45eac3401a85ac7c` |

## 迁移文件与修改方式

| 本域文件 | 方式 | 来源 | 当前 SHA-256 |
|---|---|---|---|
| [examples/records.jsonl](examples/records.jsonl) | new | `本次新增` | `0682b84791730df547c4e38c6c859de38294b9ecf1ce1beb18285050191caf3b` |
| [references/01-anti-crawl-layers.md](references/01-anti-crawl-layers.md) | adapted | `Tool/skill/crawler/references/01-anti-crawl-layers.md` | `cd87191bbce15d9fdc1da414d73a901328bc0b6616147a4043986bc3ca125d23` |
| [references/02-font-anti-crawler.md](references/02-font-anti-crawler.md) | adapted | `Tool/skill/crawler/references/02-font-anti-crawler.md` | `4fc306febfe3bab9cc15fde6d40a7de9c86b81c6fc1a7124c36658b0e16e0548` |
| [references/04-collection-engineering.md](references/04-collection-engineering.md) | adapted | `Tool/skill/crawler/references/04-collection-engineering.md` | `9e21230829d2dd4100734a4584bd08856be9dd526eb22518745ce1792f8e47ee` |
| [references/05-drift-and-regression.md](references/05-drift-and-regression.md) | adapted | `Tool/skill/crawler/references/05-drift-and-regression.md` | `d0d6b5c3e3f625c684e6a3faf2c4633a3a76ea8595bd32fe88119dd588745dee` |
| [references/_index.md](references/_index.md) | new | `本次新增` | `924d3feb3b676507d0eeb3f216b6f3ebbd7a5101b869b9e7c3b2aee67da7e8de` |
| [references/execution.md](references/execution.md) | integration | `Tool/skill/crawler/SKILL.md` | `31783743594770ea006569d086072a05074c7ccb20df74a056829e4944da98b2` |
| [scripts/collection_quality.py](scripts/collection_quality.py) | new | `本次新增` | `ee8e2cb389983e0f716fe6e59abbf5bf68a43950533aa0bedca4f663a86885d7` |
| [SKILL.md](SKILL.md) | adapted | `Tool/skill/crawler/SKILL.md` | `d682e56facff4d4c36ef59b1ee130e9a6fee944529eb6a23e50f386b168e34b7` |

## 可复核的上游/规范定位

下列从旧文件及本次衔接的引用提取；本次没有联网，历史示例/外部文档不构成依赖可用或许可授权的证明。上游没有本地许可证据时状态为待核。

- <https://api/list?page=> — 定位待在线复核；该页许可未单独核实。
- <https://httpbin.org/ip> — 定位待在线复核；该页许可未单独核实。

## 清单说明

[migration-manifest.json](migration-manifest.json) 收录本域所有内容文件及本 PROVENANCE 的落盘摘要，清单本身不自哈希。跨域总验证结果 integrity-results.json 不入本域摘要清单，避免结果包含自身摘要的循环。旧来源固定提交的可复核性不依赖临时构建目录。
