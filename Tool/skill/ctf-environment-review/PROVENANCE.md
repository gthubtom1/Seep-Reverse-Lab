# ctf-environment-review 来源与变更记录

- 旧源：`D:/Project/SEEP-Workbench`，只读。
- 固定提交：`2d84c02d1387d78cbd735d53fa1395757539bd23`；旧目录：`Tool/skill/ctf-sandbox/`。
- 目标目录名与 SKILL frontmatter `name` 保留。SKILL 为领域工作流改写，索引按需路由；保留适用实质资料，修复缺失路径并编写执行衔接，未把旧工具表当安装状态。
- `imported` 为字节相同，`adapted` 为节选/内容或路径修订，`integration` 为根据旧入口补写衔接，`new` 为本次新增。来源哈希以固定提交原始 blob 字节计算，目标哈希以落盘字节计算，不混用。
- 没有复制完整旧系统、全量 payload、自动安装器或其他领域目录。工具与业务的真实集成在本次均未实跑；本地检查与外部待核分开记录。

## 许可与归属

旧提交根 `LICENSE` 已在本地读取，文本为 GNU GPL Version 3，SHA-256 `129a6bd71b26d1a0d089c6fd6e1b6a16ba0e3c27b17d0f8a3e97b0eed21b7956`，与目标 [根 LICENSE](../../../LICENSE) 摘要一致。源项目自有材料沿用该文本；未据此覆盖各文件原有第三方许可声明。许可证原文入口：https://www.gnu.org/licenses/gpl-3.0.html 。

第三方头中出现的许可仅作为已有声明保留；本次未联网核查上游 LICENSE、作者权利链或固定上游 URL 当前有效性。没有单文件许可证/明确声明的第三方资料记为**待核**；链接是可复核定位，不声称已在线验证许可兼容。新增衔接与辅助代码遵循本仓库根 LICENSE，保留旧材料的署名与适用例外。

### 旧文件署名声明（本地可核）

> Attribution: distilled from ljagiello/ctf-skills @ 20d182d9377f0467830f314bb0f843cae4dbf55e (MIT License). Reorganized for NEW-SEP reference use.

对应上游：https://github.com/ljagiello/ctf-skills/tree/20d182d9377f0467830f314bb0f843cae4dbf55e 。MIT 声明来自旧头；许可证正文待核，未沿用旧 SKILL 对整个旧源“MIT”的说法。

## 旧源原始文件 SHA-256

包含实际阅读/借鉴的旧入口、参考索引、资料与脚本；未迁入的 consulted 脚本不代表已作为依赖引入。

| 固定提交内路径 | 原始 SHA-256 |
|---|---|
| `Tool/skill/ctf-sandbox/SKILL.md` | `a6f4c1844e8e69e5967a07e7ae54064b2fe7e666b3f43bcdff425564489d81e6` |
| `Tool/skill/ctf-sandbox/references/_index.md` | `dc47a81bea8a0dea146dc94c9ac71ce606c3c58ebb17494865316d4d8312faad` |
| `Tool/skill/ctf-sandbox/references/ctfskills-ctf-crypto-classic-ciphers.md` | `5fa075138a5e47b94af5e472c0b606af5dc84fb0794815172b250d711c658451` |
| `Tool/skill/ctf-sandbox/references/ctfskills-ctf-misc-encodings.md` | `c2af4b927337d5b0abd6df7b1e2e5d97a759dd987d2dc9388d2ab6c9946c714d` |
| `Tool/skill/ctf-sandbox/references/seep-ctf-isolation-review.md` | `38a8d61f8e3c35ad6ef73bcee78ef3b66d99ec586acf1fc35091fce18f0212fe` |
| `Tool/skill/ctf-sandbox/references/seep-offline-image-and-transform-evidence.md` | `7850ce6a455d5dfa18258ca76c40b8ee6d995fe30ff855696d012a1f117d2ddf` |
| `Tool/skill/ctf-sandbox/references/seep-offline-pcap-evidence.md` | `081f6a42f3ee14d98ee50ac0d97542ea7d93f1112a17ee9f274ab1352b1b221a` |

## 迁移文件与修改方式

| 本域文件 | 方式 | 来源 | 当前 SHA-256 |
|---|---|---|---|
| [references/_index.md](references/_index.md) | new | `本次新增` | `ec34afbe8a08864ee90bb0777a682481ae329788a0a8ce3692b369f18d8c4ada` |
| [references/ctfskills-ctf-crypto-classic-ciphers.md](references/ctfskills-ctf-crypto-classic-ciphers.md) | adapted | `Tool/skill/ctf-sandbox/references/ctfskills-ctf-crypto-classic-ciphers.md` | `23694b00128af8d40250b3846077371c6b519c67231b698b621d3aa3c63bd2c7` |
| [references/ctfskills-ctf-misc-encodings.md](references/ctfskills-ctf-misc-encodings.md) | adapted | `Tool/skill/ctf-sandbox/references/ctfskills-ctf-misc-encodings.md` | `9d2d8994ca5c7d4e821d4b4c398406b27e092539c08cbd2c42d28dfb18d7d80c` |
| [references/execution.md](references/execution.md) | integration | `Tool/skill/ctf-sandbox/SKILL.md` | `fef99efa19d59a242aac3a1b9dc21b90699e471b12497ca7fe670407fd83c52d` |
| [references/seep-ctf-isolation-review.md](references/seep-ctf-isolation-review.md) | imported | `Tool/skill/ctf-sandbox/references/seep-ctf-isolation-review.md` | `38a8d61f8e3c35ad6ef73bcee78ef3b66d99ec586acf1fc35091fce18f0212fe` |
| [references/seep-offline-image-and-transform-evidence.md](references/seep-offline-image-and-transform-evidence.md) | imported | `Tool/skill/ctf-sandbox/references/seep-offline-image-and-transform-evidence.md` | `7850ce6a455d5dfa18258ca76c40b8ee6d995fe30ff855696d012a1f117d2ddf` |
| [references/seep-offline-pcap-evidence.md](references/seep-offline-pcap-evidence.md) | imported | `Tool/skill/ctf-sandbox/references/seep-offline-pcap-evidence.md` | `081f6a42f3ee14d98ee50ac0d97542ea7d93f1112a17ee9f274ab1352b1b221a` |
| [scripts/decode_layers.py](scripts/decode_layers.py) | new | `本次新增` | `28919f63f2cac28deffee61379207172ce7b2ed2e1f6a08595f572e37998d9bd` |
| [SKILL.md](SKILL.md) | adapted | `Tool/skill/ctf-sandbox/SKILL.md` | `45be888fb76c001b95d7599d8a7b2e8415b4ad99fac79ff48b57c7d82224a633` |

## 可复核的上游/规范定位

下列从旧文件及本次衔接的引用提取；本次没有联网，历史示例/外部文档不构成依赖可用或许可授权的证明。上游没有本地许可证据时状态为待核。

- <https://> — 定位待在线复核；该页许可未单独核实。
- <https://docs.ctfd.io/docs/deployment/installation/> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/docker/docs/blob/main/content/manuals/engine/security/rootless/_index.md> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/gchq/CyberChef/blob/master/README.md> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/ljagiello/ctf-skills> — 定位待在线复核；该页许可未单独核实。
- <https://quipqiup.com/> — 定位待在线复核；该页许可未单独核实。
- <https://vii5ard.github.io/whitespace/> — 定位待在线复核；该页许可未单独核实。
- <https://www.sleuthkit.org/sleuthkit/man/fls.html> — 定位待在线复核；该页许可未单独核实。
- <https://www.wireshark.org/docs/wsug_html_chunked/ChAdvFollowStreamSection.html> — 定位待在线复核；该页许可未单独核实。
- <https://www.wireshark.org/docs/wsug_html_chunked/ChWorkBuildDisplayFilterSection.html> — 定位待在线复核；该页许可未单独核实。

## 清单说明

[migration-manifest.json](migration-manifest.json) 收录本域所有内容文件及本 PROVENANCE 的落盘摘要，清单本身不自哈希。跨域总验证结果 integrity-results.json 不入本域摘要清单，避免结果包含自身摘要的循环。旧来源固定提交的可复核性不依赖临时构建目录。
