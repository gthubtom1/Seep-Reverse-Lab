# api-security-review 来源与变更记录

- 旧源：`D:/Project/SEEP-Workbench`，只读。
- 固定提交：`2d84c02d1387d78cbd735d53fa1395757539bd23`；旧目录：`Tool/skill/api-security/`。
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
| `Tool/skill/api-security/SKILL.md` | `c77f82e979c45517755c240cd75ae240fd9109f6056cead86582b11207562f58` |
| `Tool/skill/api-security/references/_index.md` | `cfc23c081e47adf7778516987275d5671ec26f0eb2b709f64b0ad4ce01406680` |
| `Tool/skill/api-security/references/defensive-api-authorization-matrix.md` | `84052bc6ed8cf8039c13e978e9c24e7bcdab86de2dde5a353613f34ae4065c59` |
| `Tool/skill/api-security/references/defensive-api-deployed-inventory.md` | `6496c95b7d952bd8610c4b7d93c4f31272a71adddeda8e0d5b698d034ae34ea0` |
| `Tool/skill/api-security/references/defensive-api-field-contract.md` | `8dc675df425e68d909cb775a896f9f9e601b0ad8fab8bf05469fd96af744b24a` |
| `Tool/skill/api-security/references/defensive-api-identity-lifecycle.md` | `b38d92e1b3bcaf70f70886891be77fa105a9f81c44e8d60eda26323793ac5bc5` |
| `Tool/skill/api-security/references/defensive-api-resource-budget.md` | `214cd0e6e7fb5a5e20e0080118cb08af0a7bbd8a5397fd54d4d64d4c2631eb2b` |
| `Tool/skill/api-security/references/rest-graphql-testing.md` | `0bb12f409e74104f89f96f53c57ca246677c447fe33e7ff887f0bae6dba8f7ea` |

## 迁移文件与修改方式

| 本域文件 | 方式 | 来源 | 当前 SHA-256 |
|---|---|---|---|
| [examples/authorization-results.json](examples/authorization-results.json) | new | `本次新增` | `c7429e281aed0ddef1c43ddcb0dd02937491272eb4f315bc827741c3bdf6fa46` |
| [references/_index.md](references/_index.md) | new | `本次新增` | `cc3a0ac238363deba9b23d9fd5ac85d2573c057f0236370ca9fb9afc0ff0a9b2` |
| [references/defensive-api-authorization-matrix.md](references/defensive-api-authorization-matrix.md) | imported | `Tool/skill/api-security/references/defensive-api-authorization-matrix.md` | `84052bc6ed8cf8039c13e978e9c24e7bcdab86de2dde5a353613f34ae4065c59` |
| [references/defensive-api-deployed-inventory.md](references/defensive-api-deployed-inventory.md) | imported | `Tool/skill/api-security/references/defensive-api-deployed-inventory.md` | `6496c95b7d952bd8610c4b7d93c4f31272a71adddeda8e0d5b698d034ae34ea0` |
| [references/defensive-api-field-contract.md](references/defensive-api-field-contract.md) | imported | `Tool/skill/api-security/references/defensive-api-field-contract.md` | `8dc675df425e68d909cb775a896f9f9e601b0ad8fab8bf05469fd96af744b24a` |
| [references/defensive-api-identity-lifecycle.md](references/defensive-api-identity-lifecycle.md) | imported | `Tool/skill/api-security/references/defensive-api-identity-lifecycle.md` | `b38d92e1b3bcaf70f70886891be77fa105a9f81c44e8d60eda26323793ac5bc5` |
| [references/defensive-api-resource-budget.md](references/defensive-api-resource-budget.md) | imported | `Tool/skill/api-security/references/defensive-api-resource-budget.md` | `214cd0e6e7fb5a5e20e0080118cb08af0a7bbd8a5397fd54d4d64d4c2631eb2b` |
| [references/execution.md](references/execution.md) | integration | `Tool/skill/api-security/SKILL.md` | `2c0ed139a3a7eca89147667a5b0dccb39b503ef48ae292dd420230e86d251acf` |
| [references/rest-graphql-testing.md](references/rest-graphql-testing.md) | adapted | `Tool/skill/api-security/references/rest-graphql-testing.md` | `e3fad0f0a93395706adebaae0373230e8d42373c7b63e77c3d61fc69cb189517` |
| [scripts/check_results.py](scripts/check_results.py) | new | `本次新增` | `c1103c39de814b2649ffb30f1b48d2009cc08ee630eabaefedafc82efe23dfbf` |
| [SKILL.md](SKILL.md) | adapted | `Tool/skill/api-security/SKILL.md` | `da13dffac3a4a37494e05dd81115c8fca7d7cd0847e23b0bdd986fd1e1085f19` |
| [tests/test_check_results.py](tests/test_check_results.py) | new | `本次本地合成 CLI 回归；无旧源文件` | `f4574034eb75f6ab1fb4126220b4e82f8c1799d09620e413bae17f75fc6273da` |

## 可复核的上游/规范定位

下列从旧文件及本次衔接的引用提取；本次没有联网，历史示例/外部文档不构成依赖可用或许可授权的证明。上游没有本地许可证据时状态为待核。

- <http://169.254.169.254/latest/meta-data/> — 定位待在线复核；该页许可未单独核实。
- <http://metadata.google.internal/> — 定位待在线复核；该页许可未单独核实。
- <https://graphql.org/learn/security/> — 定位待在线复核；该页许可未单独核实。
- <https://owasp.org/API-Security/> — 定位待在线复核；该页许可未单独核实。
- <https://owasp.org/API-Security/editions/2023/en/0xa1-broken-object-level-authorization/#how-to-prevent> — 定位待在线复核；该页许可未单独核实。
- <https://owasp.org/API-Security/editions/2023/en/0xa2-broken-authentication/#how-to-prevent> — 定位待在线复核；该页许可未单独核实。
- <https://owasp.org/API-Security/editions/2023/en/0xa3-broken-object-property-level-authorization/#how-to-prevent> — 定位待在线复核；该页许可未单独核实。
- <https://owasp.org/API-Security/editions/2023/en/0xa4-unrestricted-resource-consumption/#how-to-prevent> — 定位待在线复核；该页许可未单独核实。
- <https://owasp.org/API-Security/editions/2023/en/0xa5-broken-function-level-authorization/#how-to-prevent> — 定位待在线复核；该页许可未单独核实。
- <https://owasp.org/API-Security/editions/2023/en/0xa9-improper-inventory-management/#how-to-prevent> — 定位待在线复核；该页许可未单独核实。

## 最小修复与离线回归

本次仅为迁移后本地比较器补充范围声明和合成回归，旧源清单与许可归属保持原记录。新测试由本次编写，遵循本仓库根 LICENSE；未编造旧源路径、上游授权或在线核验结果。

比较器保留位置参数、total/passed/failed 和 0/1/2 返回码，在正常及输入错误 JSON 中追加 `coverage_checked: false` 和原因。未增加请求执行、自动计划或矩阵验收接口。案件交接按既有 notes 保留原领域状态与限制，不自动升级为 validated。

实际运行：`python -B -m unittest discover -s tests -v`，新增 7 项全部通过、0 失败、0 跳过。覆盖既有两行示例、单条 deny 仍明确未核覆盖、决定不符、拒绝后状态变更、重复 ID、空输入和缺状态证据。均为临时合成文件及离线 CLI 调用，不联网、不运行目标。

深度判定：能检查已提交记录的决定/状态断言和基本输入结构，不能证明 API 执行事实或授权矩阵完整。项目仍需提供计划用例分母、正常/拒绝对照、真实请求/响应与持久状态证据；单条通过不构成完整验收。

## 清单说明

[migration-manifest.json](migration-manifest.json) 收录本域所有内容文件及本 PROVENANCE 的落盘摘要，清单本身不自哈希。跨域总验证结果 integrity-results.json 不入本域摘要清单，避免结果包含自身摘要的循环。旧来源固定提交的可复核性不依赖临时构建目录。
