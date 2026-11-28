# human-verification-review 来源与变更记录

- 旧源：`D:/Project/SEEP-Workbench`，只读。
- 固定提交：`2d84c02d1387d78cbd735d53fa1395757539bd23`；旧目录：`Tool/skill/captcha/`。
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
| `Tool/skill/captcha/SKILL.md` | `51e7650f29c4fe80fee372f592c122f5ea313762bd595d8bfee2dc235ba258c2` |
| `Tool/skill/captcha/references/01-types-and-judgment.md` | `1291692278833a8e9c2a62287d444e829b3971805f63b1ea6c3161b8d582a050` |
| `Tool/skill/captcha/references/02-recognition.md` | `6f8add4e24e762cbca5577c55c89439b44762d577a2a9788125dbd6e7ed342fd` |
| `Tool/skill/captcha/references/03-trajectory.md` | `aaa6b1dd630106d38cb8b6b83af5b2c975e6234d4757b27515e7f13067c67a52` |
| `Tool/skill/captcha/references/04-evidence-ticket-pow.md` | `939883a05d274a99a7ea054e81e1b280afd770423f39ac5636356ba9d65a027c` |
| `Tool/skill/captcha/references/05-drift-and-monitoring.md` | `8c77200645ac5a0c4652545b45157802505bc292c8ae25f48c9a107524a6fd5c` |
| `Tool/skill/captcha/references/_index.md` | `68a16a5af334d650b3fe1b3a1ff0b268fce79f0e26f0cb75a1e2a99dc667282b` |

## 迁移文件与修改方式

| 本域文件 | 方式 | 来源 | 当前 SHA-256 |
|---|---|---|---|
| [references/01-types-and-judgment.md](references/01-types-and-judgment.md) | adapted | `Tool/skill/captcha/references/01-types-and-judgment.md` | `37165607e61570d36d585795df50ce586c8a906bfb4de2d0cb3d972bf760652d` |
| [references/02-recognition.md](references/02-recognition.md) | adapted | `Tool/skill/captcha/references/02-recognition.md` | `929f63f35d1bdfe47926b0885d07ea72fc38d3fbab8bf8696b9aa67e77b452af` |
| [references/03-trajectory.md](references/03-trajectory.md) | adapted | `Tool/skill/captcha/references/03-trajectory.md` | `ad1492d3fb9fa46b39bba263c39bb20c190cffa562d8ebe79d852070dc2ba1ff` |
| [references/04-evidence-ticket-pow.md](references/04-evidence-ticket-pow.md) | adapted | `Tool/skill/captcha/references/04-evidence-ticket-pow.md` | `51114063e6c113d8cf92c85fecd2b30c53a052ecfdacfa2bc84c5d6ff5d7f780` |
| [references/05-drift-and-monitoring.md](references/05-drift-and-monitoring.md) | adapted | `Tool/skill/captcha/references/05-drift-and-monitoring.md` | `11ab16336d6a0550139af8a3f1a4f78844b4e5dc4e7f154bec830e7944519d71` |
| [references/_index.md](references/_index.md) | new | `本次新增` | `ca8748abd65b16e015b59c2726679add93ee2bb77b74a8403fd2004365dbb057` |
| [references/execution.md](references/execution.md) | integration | `Tool/skill/captcha/SKILL.md` | `dd2980837dc4b9ab8c60f150cacbfc6c8117498e1538daea4c45d874859beae4` |
| [scripts/coordinate_check.py](scripts/coordinate_check.py) | new | `本次新增` | `3d436d9fcb8453ba4ceb402ac036efb0373001728f923b892463af02bc819364` |
| [SKILL.md](SKILL.md) | adapted | `Tool/skill/captcha/SKILL.md` | `42f309c64894f130d9da9acdd5f057acec4cabd8bf2325dbb41b445bc2c6f5e1` |

## 可复核的上游/规范定位

下列从旧文件及本次衔接的引用提取；本次没有联网，历史示例/外部文档不构成依赖可用或许可授权的证明。上游没有本地许可证据时状态为待核。

- <https://target/page> — 定位待在线复核；该页许可未单独核实。

## 清单说明

[migration-manifest.json](migration-manifest.json) 收录本域所有内容文件及本 PROVENANCE 的落盘摘要，清单本身不自哈希。跨域总验证结果 integrity-results.json 不入本域摘要清单，避免结果包含自身摘要的循环。旧来源固定提交的可复核性不依赖临时构建目录。
