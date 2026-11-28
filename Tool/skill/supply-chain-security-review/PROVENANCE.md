# supply-chain-security-review 来源与变更记录

- 旧源：`D:/Project/SEEP-Workbench`，只读。
- 固定提交：`2d84c02d1387d78cbd735d53fa1395757539bd23`；旧目录：`Tool/skill/supply-chain-security/`。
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
| `Tool/skill/supply-chain-security/SKILL.md` | `bce92b8c172abcd2f9428f02ab2775e28139fad67718936e7564fabf5c47b88c` |
| `Tool/skill/supply-chain-security/references/_index.md` | `59f5bf918da528f497cafaaf3b0f87b145dcefc7f76fb4000cda3c03b946989b` |
| `Tool/skill/supply-chain-security/references/cicd-pipeline-security.md` | `6e8dbec4e75b25b293aa20cd3e2b910cf268b8d4f3975aef0d3960addfccf518` |
| `Tool/skill/supply-chain-security/references/distilled-provenance-cloud-trust.md` | `d65c1953327eb9e703d2b94772dbecd9e8694bda0660f41c6d6051b6d5ba9f74` |
| `Tool/skill/supply-chain-security/references/sbom-sca-methodology.md` | `97c54111804c7539f1ddb5e9c06cd0fc6287c825a5dfb5abce3416d951ee8722` |

## 迁移文件与修改方式

| 本域文件 | 方式 | 来源 | 当前 SHA-256 |
|---|---|---|---|
| [examples/bom.json](examples/bom.json) | new | `本次新增` | `5511e424d876b660efd7a47d88918d9da9898b4b1277960cc33aeb724e2af0c6` |
| [references/_index.md](references/_index.md) | new | `本次新增` | `aa83dc30aa4c7b4290b4f3d78682cf6924ee18c654bffffbd11d977d0f262a4c` |
| [references/cicd-pipeline-security.md](references/cicd-pipeline-security.md) | adapted | `Tool/skill/supply-chain-security/references/cicd-pipeline-security.md` | `86ee64a3acbad75d81df30152d8c8cf156ffafff0412e4d690130e7b8066fc69` |
| [references/distilled-provenance-cloud-trust.md](references/distilled-provenance-cloud-trust.md) | adapted | `Tool/skill/supply-chain-security/references/distilled-provenance-cloud-trust.md` | `3a3a21b932fcd455da6261aaf0eb1b35344a8a30d357e519bedb5fa4e25ee521` |
| [references/execution.md](references/execution.md) | integration | `Tool/skill/supply-chain-security/SKILL.md` | `b1544288803843f3d274f03512c89d7cba0529adfedfaaaccc19d9030af207bd` |
| [references/sbom-sca-methodology.md](references/sbom-sca-methodology.md) | adapted | `Tool/skill/supply-chain-security/references/sbom-sca-methodology.md` | `8a5df3f126040d8660071ec4efdd3e6330b736bdc5a2bd981c5109dca95a6cf1` |
| [scripts/inspect_sbom.py](scripts/inspect_sbom.py) | new | `本次新增` | `25e52386a47f10ce1412e1f27d2bc4aa7105a0bb3156aaac7bad42205661fe7d` |
| [SKILL.md](SKILL.md) | adapted | `Tool/skill/supply-chain-security/SKILL.md` | `17674dd800ee26da75e86e0b28b97200985b410e1a5a81016818e6896eadb4d2` |

## 可复核的上游/规范定位

下列从旧文件及本次衔接的引用提取；本次没有联网，历史示例/外部文档不构成依赖可用或许可授权的证明。上游没有本地许可证据时状态为待核。

- <https://cyclonedx.org/specification/overview/> — 定位待在线复核；该页许可未单独核实。
- <https://docs.github.com/en/actions/how-tos/secure-your-work/security-harden-deployments/oidc-in-aws> — 定位待在线复核；该页许可未单独核实。
- <https://docs.github.com/en/actions/security-for-github-actions> — 定位待在线复核；该页许可未单独核实。
- <https://docs.sigstore.dev/cosign/verifying/verify/> — 定位待在线复核；该页许可未单独核实。
- <https://nvd.nist.gov> — 定位待在线复核；该页许可未单独核实。
- <https://osv.dev> — 定位待在线复核；该页许可未单独核实。
- <https://osv.dev/> — 定位待在线复核；该页许可未单独核实。
- <https://raw.githubusercontent.com/anchore/syft/main/install.sh> — 定位待在线复核；该页许可未单独核实。
- <https://slsa.dev/spec/v1.2/verifying-artifacts> — 定位待在线复核；该页许可未单独核实。
- <https://spdx.dev/> — 定位待在线复核；该页许可未单独核实。

## 清单说明

[migration-manifest.json](migration-manifest.json) 收录本域所有内容文件及本 PROVENANCE 的落盘摘要，清单本身不自哈希。跨域总验证结果 integrity-results.json 不入本域摘要清单，避免结果包含自身摘要的循环。旧来源固定提交的可复核性不依赖临时构建目录。
