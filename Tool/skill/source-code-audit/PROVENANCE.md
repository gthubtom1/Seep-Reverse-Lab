# source-code-audit 来源与变更记录

- 旧源：`D:/Project/SEEP-Workbench`，只读。
- 固定提交：`2d84c02d1387d78cbd735d53fa1395757539bd23`；旧目录：`Tool/skill/code-audit/`。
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
| `Tool/skill/code-audit/SKILL.md` | `4484d923856e02be9c2c3ed9b1db0989304bce82befbd2740a06a413bc0acf96` |
| `Tool/skill/code-audit/references/_index.md` | `5d6bdfb032cbe6afa3dc6715a776d705b3146f327338292a5113065324f54aa1` |
| `Tool/skill/code-audit/references/sast-review-checklist.md` | `3d603986a782f6ebdcb899d32bce2e668d06c19745df7a45e8fa5ccee6cf7d09` |
| `Tool/skill/code-audit/references/seep-asvs-scope-and-architecture.md` | `f9116f62a0c2618ffb225d8a206a3f1e3a5f4193a426f63c2b39c49ca234b9fa` |
| `Tool/skill/code-audit/references/seep-authorization-policy-and-effects.md` | `2b833e9a5a46f199f3207dcc787d786f71c7ce5be3a4043313f05e196164cfbc` |
| `Tool/skill/code-audit/references/seep-deserialization-trust-and-schema.md` | `bd02de68987ec512aa4aca7502f681dea20b53a63857a87a8ed6b0193408773b` |
| `Tool/skill/code-audit/references/seep-interpreter-boundary-review.md` | `ab225e4f7335df776748f22c6c606b5a4e89d6494b1e42d7b7514249c523c971` |
| `Tool/skill/code-audit/references/seep-sast-root-cause-triage.md` | `9b77a79a6b487294b94315ad33cf64822befddc30b6503783d63273bd172fe7e` |

## 迁移文件与修改方式

| 本域文件 | 方式 | 来源 | 当前 SHA-256 |
|---|---|---|---|
| [references/_index.md](references/_index.md) | new | `本次新增` | `d234c181f64715bb1e4e68bfb25d91eb9d814b0309a3a18111176aa12b3230a4` |
| [references/execution.md](references/execution.md) | integration | `Tool/skill/code-audit/SKILL.md` | `aae555d857b38c8070f6ec1bcb46e92b1115abe14e798d9c11bb4472b07b980f` |
| [references/sast-review-checklist.md](references/sast-review-checklist.md) | imported | `Tool/skill/code-audit/references/sast-review-checklist.md` | `3d603986a782f6ebdcb899d32bce2e668d06c19745df7a45e8fa5ccee6cf7d09` |
| [references/seep-asvs-scope-and-architecture.md](references/seep-asvs-scope-and-architecture.md) | imported | `Tool/skill/code-audit/references/seep-asvs-scope-and-architecture.md` | `f9116f62a0c2618ffb225d8a206a3f1e3a5f4193a426f63c2b39c49ca234b9fa` |
| [references/seep-authorization-policy-and-effects.md](references/seep-authorization-policy-and-effects.md) | imported | `Tool/skill/code-audit/references/seep-authorization-policy-and-effects.md` | `2b833e9a5a46f199f3207dcc787d786f71c7ce5be3a4043313f05e196164cfbc` |
| [references/seep-deserialization-trust-and-schema.md](references/seep-deserialization-trust-and-schema.md) | imported | `Tool/skill/code-audit/references/seep-deserialization-trust-and-schema.md` | `bd02de68987ec512aa4aca7502f681dea20b53a63857a87a8ed6b0193408773b` |
| [references/seep-interpreter-boundary-review.md](references/seep-interpreter-boundary-review.md) | imported | `Tool/skill/code-audit/references/seep-interpreter-boundary-review.md` | `ab225e4f7335df776748f22c6c606b5a4e89d6494b1e42d7b7514249c523c971` |
| [references/seep-sast-root-cause-triage.md](references/seep-sast-root-cause-triage.md) | imported | `Tool/skill/code-audit/references/seep-sast-root-cause-triage.md` | `9b77a79a6b487294b94315ad33cf64822befddc30b6503783d63273bd172fe7e` |
| [SKILL.md](SKILL.md) | adapted | `Tool/skill/code-audit/SKILL.md` | `b1a242479d47855c94f8838ab7f509ef891e447a32f6227730471c8300ca501b` |

## 可复核的上游/规范定位

下列从旧文件及本次衔接的引用提取；本次没有联网，历史示例/外部文档不构成依赖可用或许可授权的证明。上游没有本地许可证据时状态为待核。

- <https://cwe.mitre.org/data/definitions/862.html> — 定位待在线复核；该页许可未单独核实。
- <https://cwe.mitre.org/data/definitions/863.html> — 定位待在线复核；该页许可未单独核实。
- <https://cwe.mitre.org/documents/cwe_usage/guidance.html> — 定位待在线复核；该页许可未单独核实。
- <https://cwe.mitre.org/documents/cwe_usage/quick_tips.html> — 定位待在线复核；该页许可未单独核实。
- <https://docs.github.com/en/code-security/how-tos/manage-security-alerts/manage-code-scanning-alerts/assess-alerts> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/OWASP/ASVS/blob/v5.0.0_release/5.0/en/0x04-Assessment_and_Certification.md> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/OWASP/ASVS/blob/v5.0.0_release/5.0/en/0x10-V1-Encoding-and-Sanitization.md> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/OWASP/ASVS/blob/v5.0.0_release/5.0/en/0x17-V8-Authorization.md> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/OWASP/ASVS/blob/v5.0.0_release/5.0/en/0x24-V15-Secure-Coding-and-Architecture.md> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/OWASP/CheatSheetSeries/blob/16a0ed800ae13c8b2068b29845b2acadb9e8ed79/cheatsheets/Deserialization_Cheat_Sheet.md> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Authorization_Cheat_Sheet.md> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Input_Validation_Cheat_Sheet.md> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Threat_Modeling_Cheat_Sheet.md> — 定位待在线复核；该页许可未单独核实。

## 清单说明

[migration-manifest.json](migration-manifest.json) 收录本域所有内容文件及本 PROVENANCE 的落盘摘要，清单本身不自哈希。跨域总验证结果 integrity-results.json 不入本域摘要清单，避免结果包含自身摘要的循环。旧来源固定提交的可复核性不依赖临时构建目录。
