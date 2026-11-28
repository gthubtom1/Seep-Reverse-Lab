# endpoint-detection-review 来源与变更记录

- 旧源：`D:/Project/SEEP-Workbench`，只读。
- 固定提交：`2d84c02d1387d78cbd735d53fa1395757539bd23`；旧目录：`Tool/skill/edr-bypass-re/`。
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
| `Tool/skill/edr-bypass-re/SKILL.md` | `d433af7bba01fb32a7ab84c7a5c1f169ad541be045e33566aabc853a8123e07c` |
| `Tool/skill/edr-bypass-re/references/_index.md` | `8deea7a630ad6e79ae27fbda1b5bdf0dfa44ff77c5fbda707573f824775d7632` |
| `Tool/skill/edr-bypass-re/references/seep-defender-xdr-evidence-joins.md` | `2a40fc7023d0bcb742943256177732b993ebb65935b9e63c4ca0bfbef2cb5410` |
| `Tool/skill/edr-bypass-re/references/seep-endpoint-artifact-baseline.md` | `58d1ec710614a69afc3667e9f23a697dc9077e1605b9e9d3caf9f9bb7c53500e` |
| `Tool/skill/edr-bypass-re/references/seep-sysmon-security-log-correlation.md` | `f31cd3414df8fdc9c4db1e32d7365eee543d287cd20d3cacf4eaff88979e07e4` |
| `Tool/skill/edr-bypass-re/references/seep-wef-etw-gap-attribution.md` | `df6a379ad1525e312acf75819edc6028129898b41e9dc2dc9099aacf270e0597` |

## 迁移文件与修改方式

| 本域文件 | 方式 | 来源 | 当前 SHA-256 |
|---|---|---|---|
| [references/_index.md](references/_index.md) | new | `本次新增` | `0f58b3f4ca53531858ebe3f21a264fee42341cbe53131aa9f2c81bd8b23d7691` |
| [references/execution.md](references/execution.md) | integration | `Tool/skill/edr-bypass-re/SKILL.md` | `09f58e30ba72d3d48411cbca2ca01b9d08ab8a2b839f85e37d7cf4747ed092ed` |
| [references/seep-defender-xdr-evidence-joins.md](references/seep-defender-xdr-evidence-joins.md) | imported | `Tool/skill/edr-bypass-re/references/seep-defender-xdr-evidence-joins.md` | `2a40fc7023d0bcb742943256177732b993ebb65935b9e63c4ca0bfbef2cb5410` |
| [references/seep-endpoint-artifact-baseline.md](references/seep-endpoint-artifact-baseline.md) | imported | `Tool/skill/edr-bypass-re/references/seep-endpoint-artifact-baseline.md` | `58d1ec710614a69afc3667e9f23a697dc9077e1605b9e9d3caf9f9bb7c53500e` |
| [references/seep-sysmon-security-log-correlation.md](references/seep-sysmon-security-log-correlation.md) | imported | `Tool/skill/edr-bypass-re/references/seep-sysmon-security-log-correlation.md` | `f31cd3414df8fdc9c4db1e32d7365eee543d287cd20d3cacf4eaff88979e07e4` |
| [references/seep-wef-etw-gap-attribution.md](references/seep-wef-etw-gap-attribution.md) | imported | `Tool/skill/edr-bypass-re/references/seep-wef-etw-gap-attribution.md` | `df6a379ad1525e312acf75819edc6028129898b41e9dc2dc9099aacf270e0597` |
| [SKILL.md](SKILL.md) | adapted | `Tool/skill/edr-bypass-re/SKILL.md` | `8f38e4c3849de0856b5bc3dfef61b125738ecbf7f851c814d1e12a6ab7b56202` |

## 可复核的上游/规范定位

下列从旧文件及本次衔接的引用提取；本次没有联网，历史示例/外部文档不构成依赖可用或许可授权的证明。上游没有本地许可证据时状态为待核。

- <https://attack.mitre.org/techniques/T1562/> — 定位待在线复核；该页许可未单独核实。
- <https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceevents-table> — 定位待在线复核；该页许可未单独核实。
- <https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceimageloadevents-table> — 定位待在线复核；该页许可未单独核实。
- <https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceprocessevents-table> — 定位待在线复核；该页许可未单独核实。
- <https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4688> — 定位待在线复核；该页许可未单独核实。
- <https://learn.microsoft.com/en-us/sysinternals/downloads/procmon> — 定位待在线复核；该页许可未单独核实。
- <https://learn.microsoft.com/en-us/sysinternals/downloads/sigcheck> — 定位待在线复核；该页许可未单独核实。
- <https://learn.microsoft.com/en-us/windows/security/operating-system-security/device-management/use-windows-event-forwarding-to-assist-in-intrusion-detection> — 定位待在线复核；该页许可未单独核实。
- <https://learn.microsoft.com/en-us/windows/security/operating-system-security/sysmon/overview> — 定位待在线复核；该页许可未单独核实。
- <https://learn.microsoft.com/en-us/windows/security/operating-system-security/sysmon/sysmon-events> — 定位待在线复核；该页许可未单独核实。
- <https://learn.microsoft.com/en-us/windows/win32/etw/about-event-tracing> — 定位待在线复核；该页许可未单独核实。
- <https://www.microsoft.com/en-us/research/project/detours/> — 定位待在线复核；该页许可未单独核实。

## 清单说明

[migration-manifest.json](migration-manifest.json) 收录本域所有内容文件及本 PROVENANCE 的落盘摘要，清单本身不自哈希。跨域总验证结果 integrity-results.json 不入本域摘要清单，避免结果包含自身摘要的循环。旧来源固定提交的可复核性不依赖临时构建目录。
