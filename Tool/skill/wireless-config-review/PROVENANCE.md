# wireless-config-review 来源与变更记录

- 旧源：`D:/Project/SEEP-Workbench`，只读。
- 固定提交：`2d84c02d1387d78cbd735d53fa1395757539bd23`；旧目录：`Tool/skill/wifi-wireless/`。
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
| `Tool/skill/wifi-wireless/SKILL.md` | `58255d2b0d539bf32b1e83fe38a305f615a55c9f72275fa22ec41d10a67bd981` |
| `Tool/skill/wifi-wireless/references/_index.md` | `c7b42528f1e2a7358e57256c31b7eef4b4d0233cf75c70d62476c5ffdac1497a` |
| `Tool/skill/wifi-wireless/references/wireless-lab-rules.md` | `352cf65ea6fd0c1d959749da7c0d0bfe32a1a698d92c7d44877c6f94f15a5dae` |

## 迁移文件与修改方式

| 本域文件 | 方式 | 来源 | 当前 SHA-256 |
|---|---|---|---|
| [references/_index.md](references/_index.md) | new | `本次新增` | `19aec8648756e29b3fe0d9bcc964dff7e9b42b1f37b133ae01017842eed9eabc` |
| [references/execution.md](references/execution.md) | integration | `Tool/skill/wifi-wireless/SKILL.md` | `eaf27a71a0b3e4d3ba57cce69cb7e35ad4df421ac5e861c06f89fe07bed3e89b` |
| [references/rsn-eap-and-segmentation.md](references/rsn-eap-and-segmentation.md) | new | `本次新增` | `a4c185dfdaf4bf235ec5afdf414a0b084e19b35ad070686ff71169d7dd8521cd` |
| [references/wireless-lab-rules.md](references/wireless-lab-rules.md) | imported | `Tool/skill/wifi-wireless/references/wireless-lab-rules.md` | `352cf65ea6fd0c1d959749da7c0d0bfe32a1a698d92c7d44877c6f94f15a5dae` |
| [SKILL.md](SKILL.md) | adapted | `Tool/skill/wifi-wireless/SKILL.md` | `014b5062eaea8ce728f08ebb552f0c8b64aafe8941be83df4b4ab34ffee1eb2f` |

## 可复核的上游/规范定位

下列从旧文件及本次衔接的引用提取；本次没有联网，历史示例/外部文档不构成依赖可用或许可授权的证明。上游没有本地许可证据时状态为待核。

- <https://www.nist.gov/publications/guidelines-securing-wireless-local-area-networks-wlans> — 定位待在线复核；该页许可未单独核实。
- <https://www.wi-fi.org/> — 定位待在线复核；该页许可未单独核实。

## 清单说明

[migration-manifest.json](migration-manifest.json) 收录本域所有内容文件及本 PROVENANCE 的落盘摘要，清单本身不自哈希。跨域总验证结果 integrity-results.json 不入本域摘要清单，避免结果包含自身摘要的循环。旧来源固定提交的可复核性不依赖临时构建目录。
