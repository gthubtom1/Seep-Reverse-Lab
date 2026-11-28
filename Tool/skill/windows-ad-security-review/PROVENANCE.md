# windows-ad-security-review 来源与变更记录

- 旧源：`D:/Project/SEEP-Workbench`，只读。
- 固定提交：`2d84c02d1387d78cbd735d53fa1395757539bd23`；旧目录：`Tool/skill/windows-ad/`。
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
| `Tool/skill/windows-ad/SKILL.md` | `b28fa68a844bf53221eb1bb66fb3888ec6c43c3bb9d54dd50c08ef117893928e` |
| `Tool/skill/windows-ad/references/_index.md` | `8bbe5046cc11bdf43c958a7dc13ad094f63e6c165659f66160b80b86527f505e` |
| `Tool/skill/windows-ad/references/defensive-ad-control-baseline.md` | `1bc171b6dbf4b1797d25d88babd13a3f1d2fc1ba933cb634e4dacd2ae4e7f11b` |
| `Tool/skill/windows-ad/references/defensive-directory-change-evidence.md` | `7ba7be143aa107e020b6f5c5b50e4608d36e9e284e393d27c3d4b31bed3cf06c` |
| `Tool/skill/windows-ad/references/defensive-kerberos-ticket-telemetry.md` | `5e14c6779f8727960b57db950142d9c15671c0ef48ccec354fe0bc48444413ec` |
| `Tool/skill/windows-ad/references/defensive-protected-users-rollout.md` | `1252894cffea9673ade8aad3cbf2a7cecbfd293b402eb53688fb8fb295dad3e7` |

## 迁移文件与修改方式

| 本域文件 | 方式 | 来源 | 当前 SHA-256 |
|---|---|---|---|
| [references/_index.md](references/_index.md) | new | `本次新增` | `6f035ace67461f7a48672d20651880e29ff0702bf560cd6e93c929f09f81bd12` |
| [references/defensive-ad-control-baseline.md](references/defensive-ad-control-baseline.md) | imported | `Tool/skill/windows-ad/references/defensive-ad-control-baseline.md` | `1bc171b6dbf4b1797d25d88babd13a3f1d2fc1ba933cb634e4dacd2ae4e7f11b` |
| [references/defensive-directory-change-evidence.md](references/defensive-directory-change-evidence.md) | imported | `Tool/skill/windows-ad/references/defensive-directory-change-evidence.md` | `7ba7be143aa107e020b6f5c5b50e4608d36e9e284e393d27c3d4b31bed3cf06c` |
| [references/defensive-kerberos-ticket-telemetry.md](references/defensive-kerberos-ticket-telemetry.md) | imported | `Tool/skill/windows-ad/references/defensive-kerberos-ticket-telemetry.md` | `5e14c6779f8727960b57db950142d9c15671c0ef48ccec354fe0bc48444413ec` |
| [references/defensive-protected-users-rollout.md](references/defensive-protected-users-rollout.md) | imported | `Tool/skill/windows-ad/references/defensive-protected-users-rollout.md` | `1252894cffea9673ade8aad3cbf2a7cecbfd293b402eb53688fb8fb295dad3e7` |
| [references/execution.md](references/execution.md) | integration | `Tool/skill/windows-ad/SKILL.md` | `a8e3a567addd386cd00dc7f368e06ac60c03ebc9ae1bfe58ec35a2b33988b88f` |
| [SKILL.md](SKILL.md) | adapted | `Tool/skill/windows-ad/SKILL.md` | `347841c6643271d8e11ef502d678fc04674dffdd363bfa63e5fc306052e30647` |

## 可复核的上游/规范定位

下列从旧文件及本次衔接的引用提取；本次没有联网，历史示例/外部文档不构成依赖可用或许可授权的证明。上游没有本地许可证据时状态为待核。

- <https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/audit-security-group-management> — 定位待在线复核；该页许可未单独核实。
- <https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4732> — 定位待在线复核；该页许可未单独核实。
- <https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4769> — 定位待在线复核；该页许可未单独核实。
- <https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-5136> — 定位待在线复核；该页许可未单独核实。
- <https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/security-best-practices/best-practices-for-securing-active-directory> — 定位待在线复核；该页许可未单独核实。
- <https://learn.microsoft.com/en-us/windows-server/security/credentials-protection-and-management/protected-users-security-group> — 定位待在线复核；该页许可未单独核实。

## 清单说明

[migration-manifest.json](migration-manifest.json) 收录本域所有内容文件及本 PROVENANCE 的落盘摘要，清单本身不自哈希。跨域总验证结果 integrity-results.json 不入本域摘要清单，避免结果包含自身摘要的循环。旧来源固定提交的可复核性不依赖临时构建目录。
