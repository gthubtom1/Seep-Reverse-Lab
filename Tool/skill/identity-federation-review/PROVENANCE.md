# identity-federation-review 来源与变更记录

- 旧源：`D:/Project/SEEP-Workbench`，只读。
- 固定提交：`2d84c02d1387d78cbd735d53fa1395757539bd23`；旧目录：`Tool/skill/identity-federation/`。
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
| `Tool/skill/identity-federation/SKILL.md` | `cc595bdea46f77be42515ff133b5128d778ab38fd723403091711607fce5081d` |
| `Tool/skill/identity-federation/references/_index.md` | `9f06bb8466037b52425c6d1b461c25f0e9167a3146cf28928f273c546b9d1e97` |
| `Tool/skill/identity-federation/references/hackskills-oauth-oidc-misconfiguration.md` | `0b2754debc32fdc932ae028e783a08b10ad2404c589a5fb2fdc3994b664ca519` |
| `Tool/skill/identity-federation/references/hackskills-saml-sso-assertion-attacks.md` | `d85a8abed39b45ae51017bf419ec48196872b4b1b54237a4085870b285cf3929` |
| `Tool/skill/identity-federation/references/sso-flow-checklist.md` | `33c61fe6b7bde7aae5ab60c11b2132d71dd5dcaec060ea0111b3f121a7542b73` |

## 迁移文件与修改方式

| 本域文件 | 方式 | 来源 | 当前 SHA-256 |
|---|---|---|---|
| [references/_index.md](references/_index.md) | new | `本次新增` | `b13468dcd0184b603c9faee708a5f706065d8be667142e3e2696810988ee88ca` |
| [references/execution.md](references/execution.md) | integration | `Tool/skill/identity-federation/SKILL.md` | `3681a45571010cf601d6724fd4d1dc5800a4a745eae9c47d6d4fdd96fe78cd14` |
| [references/hackskills-oauth-oidc-misconfiguration.md](references/hackskills-oauth-oidc-misconfiguration.md) | adapted | `Tool/skill/identity-federation/references/hackskills-oauth-oidc-misconfiguration.md` | `2c5172e46d9000e744f361b905885e90394fa11d021e679e81ea56be8564982c` |
| [references/hackskills-saml-sso-assertion-attacks.md](references/hackskills-saml-sso-assertion-attacks.md) | adapted | `Tool/skill/identity-federation/references/hackskills-saml-sso-assertion-attacks.md` | `63f6c8793ff214abeed671a77f6506945b1dc28ae2e9ea6bce413abd6526ad5f` |
| [references/sso-flow-checklist.md](references/sso-flow-checklist.md) | imported | `Tool/skill/identity-federation/references/sso-flow-checklist.md` | `33c61fe6b7bde7aae5ab60c11b2132d71dd5dcaec060ea0111b3f121a7542b73` |
| [SKILL.md](SKILL.md) | adapted | `Tool/skill/identity-federation/SKILL.md` | `86d3877c329f214da44d283c9931f605801cab9f36ff1a03f001494e76d3bbab` |

## 可复核的上游/规范定位

下列从旧文件及本次衔接的引用提取；本次没有联网，历史示例/外部文档不构成依赖可用或许可授权的证明。上游没有本地许可证据时状态为待核。

- <https://docs.oasis-open.org/security/saml/v2.0/> — 定位待在线复核；该页许可未单独核实。
- <https://github.com/yaklang/hack-skills> — 定位待在线复核；该页许可未单独核实。
- <https://openid.net/specs/openid-connect-core-1_0.html> — 定位待在线复核；该页许可未单独核实。
- <https://www.rfc-editor.org/rfc/rfc9700> — 定位待在线复核；该页许可未单独核实。

## 清单说明

[migration-manifest.json](migration-manifest.json) 收录本域所有内容文件及本 PROVENANCE 的落盘摘要，清单本身不自哈希。跨域总验证结果 integrity-results.json 不入本域摘要清单，避免结果包含自身摘要的循环。旧来源固定提交的可复核性不依赖临时构建目录。
