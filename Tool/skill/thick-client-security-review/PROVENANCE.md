# 来源与迁移记录

旧库：`D:/Project/SEEP-Workbench`（只读）。固定提交：`2d84c02d1387d78cbd735d53fa1395757539bd23`（用户指定 `2d84c02`）。
目标：`Tool/skill/thick-client-security-review`。旧领域：`thick-client`。现有目录名与 frontmatter name 保留；新 binary-lab-analysis 使用新稳定名称。

## 选取与改编

先阅读各旧 SKILL 与 references 索引，再选取领域方法。`verbatim` 表示原字节复制，`adapted` 表示保留方法后改写，`new` 表示依据所列旧方法编写的新辅助实现/索引。表中同时列原 SHA 和交付 SHA，二者相同才是原样迁入。

移除旧全局 journal/ops/工具索引/自举依赖；不导入全局 AGENTS、模型防拒绝指令或大型攻击载荷归档。参考内链接改为本地可解析路径。脚本默认不联网/不装工具/不运行目标。Ghidra/BN exporter 需要真实工具，不能由语法检查替代 API 烟测。

## 旧源清单

| 旧源路径 | SHA-256（提交中的原始字节） |
|---|---|
| [`Tool/skill/thick-client/SKILL.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/thick-client/SKILL.md) | `44f8fa9b43387833cfde943506a0a7d5cfe1ba4af41377b839f45794db0a382b` |
| [`Tool/skill/thick-client/references/seep-native-managed-static-inventory.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/thick-client/references/seep-native-managed-static-inventory.md) | `5d01c8b0fb71de92f0dfae40bdb76b0ceb0dd1dd2ddeeee68d9acc1e2eb08fb4` |
| [`Tool/skill/thick-client/references/seep-runtime-evidence-alignment.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/thick-client/references/seep-runtime-evidence-alignment.md) | `1eccb72c8b1f85fc683d980d84ba29b250e0dc98dd390d5d3818146ec3bcb21a` |
| [`Tool/skill/thick-client/references/thick-client-checklist.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/thick-client/references/thick-client-checklist.md) | `c9e593a932ffa3f45b5a183ca9c0f0852a607ca69dd44589bb73900c12e56682` |

## 交付文件与摘要

| 本地文件 | 迁移方式 | 旧源路径 | SHA-256（交付原始字节） |
|---|---|---|---|
| [SKILL.md](SKILL.md) | adapted | `Tool/skill/thick-client/SKILL.md` | `550dd4e96f80c8e248ed37620f9d6a163ce0849cf37a2cc2129e0aa707030991` |
| [references/_index.md](references/_index.md) | new local index | `Tool/skill/thick-client/SKILL.md` | `411932e94a4afbe7fdbbf2d38df7a516b75230b1545ae5165ec43e87efc36e86` |
| [references/ipc-update-testing.md](references/ipc-update-testing.md) | adapted | `Tool/skill/thick-client/SKILL.md` | `c9d5c4adb41cc2bd983d63113491645e1240d901c92f4e9ad0d91bcb5add9254` |
| [references/seep-native-managed-static-inventory.md](references/seep-native-managed-static-inventory.md) | verbatim | `Tool/skill/thick-client/references/seep-native-managed-static-inventory.md` | `5d01c8b0fb71de92f0dfae40bdb76b0ceb0dd1dd2ddeeee68d9acc1e2eb08fb4` |
| [references/seep-runtime-evidence-alignment.md](references/seep-runtime-evidence-alignment.md) | verbatim | `Tool/skill/thick-client/references/seep-runtime-evidence-alignment.md` | `1eccb72c8b1f85fc683d980d84ba29b250e0dc98dd390d5d3818146ec3bcb21a` |
| [references/thick-client-checklist.md](references/thick-client-checklist.md) | verbatim | `Tool/skill/thick-client/references/thick-client-checklist.md` | `c9e593a932ffa3f45b5a183ca9c0f0852a607ca69dd44589bb73900c12e56682` |

PROVENANCE.md 自身不列自引用摘要；它不从旧库原样导入。

## 上游与许可可核项

本地旧库根 [LICENSE](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/LICENSE) 可核为 GNU GPL version 3 文本，SHA-256 `129a6bd71b26d1a0d089c6fd6e1b6a16ba0e3c27b17d0f8a3e97b0eed21b7956`。这只证明仓库的声明，不据此覆盖第三方资料或工具许可。旧 SKILL frontmatter 的 MIT/allowed-tools 等字段未当作独立许可证明迁入。

第三方内容若旧文有署名，以下原声明保留为可追溯线索；本次未联网核验上游许可、版本或链接可达性，也未找到对应第三方 LICENSE 副本，具体授权/再分发范围待核。工具网站的许可与本技能改编文本的许可分开，不编造许可结论。

旧源中保留的上游链接线索（离线提取，许可/可达性待核）：

- https://ghidra.re/ghidra_docs/GhidraClass/Beginner/Introduction_to_Ghidra_Student_Guide.html
- https://github.com/MicrosoftDocs/windows-driver-docs/blob/staging/windows-driver-docs-pr/debugger/symbol-path.md
- https://github.com/NationalSecurityAgency/ghidra/blob/master/GhidraDocs/GettingStarted.md
- https://github.com/NationalSecurityAgency/ghidra/blob/master/GhidraDocs/GhidraClass/Debugger/A2-UITour.md
- https://github.com/NationalSecurityAgency/ghidra/blob/master/GhidraDocs/GhidraClass/Debugger/A5-Navigation.md
- https://github.com/icsharpcode/ILSpy/blob/master/README.md
- https://github.com/lucasg/Dependencies/blob/master/README.md
- https://learn.microsoft.com/en-us/sysinternals/downloads/procmon

## 运行检查

本次本地结构检查通过：frontmatter name 保持 thick-client-security-review，必需章节齐全，本地 Markdown 文件链接有效，全部交付文件 SHA-256 与本表一致，无旧全局硬依赖。目录共 7 文件（含 5 份 references，其中 1 份索引）。

未安装/运行客户端、启动代理或发 IPC 消息；安装包、更新链与运行测试须绑定具体自有目标后执行，未执行项保持未验证。
