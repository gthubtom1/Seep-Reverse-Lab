# 来源与迁移记录

旧库：`D:/Project/SEEP-Workbench`（只读）。固定提交：`2d84c02d1387d78cbd735d53fa1395757539bd23`（用户指定 `2d84c02`）。
目标：`Tool/skill/hardware-evidence-review`。旧领域：`hardware-security`。现有目录名与 frontmatter name 保留；新 binary-lab-analysis 使用新稳定名称。

## 选取与改编

先阅读各旧 SKILL 与 references 索引，再选取领域方法。`verbatim` 表示原字节复制，`adapted` 表示保留方法后改写，`new` 表示依据所列旧方法编写的新辅助实现/索引。表中同时列原 SHA 和交付 SHA，二者相同才是原样迁入。

移除旧全局 journal/ops/工具索引/自举依赖；不导入全局 AGENTS、模型防拒绝指令或大型攻击载荷归档。参考内链接改为本地可解析路径。脚本默认不联网/不装工具/不运行目标。Ghidra/BN exporter 需要真实工具，不能由语法检查替代 API 烟测。

## 旧源清单

| 旧源路径 | SHA-256（提交中的原始字节） |
|---|---|
| [`Tool/skill/hardware-security/SKILL.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/hardware-security/SKILL.md) | `ab9d7fd1e377fc4e2bd5fbfa746f027659bb5f492e6bb7a92a4db134fd80d766` |
| [`Tool/skill/hardware-security/references/debug-interface-triage.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/hardware-security/references/debug-interface-triage.md) | `e74f1cb8c9ad43f4c1f82a0422a958d7c9230b285ffa02dac27554e2db95f62b` |

## 交付文件与摘要

| 本地文件 | 迁移方式 | 旧源路径 | SHA-256（交付原始字节） |
|---|---|---|---|
| [SKILL.md](SKILL.md) | adapted | `Tool/skill/hardware-security/SKILL.md` | `ed7a77aa4e48c53481f8fb9d02fc893373113b2284fc25c448703f188c0c4ad1` |
| [references/_index.md](references/_index.md) | new local index | `Tool/skill/hardware-security/SKILL.md` | `4f7e4f75f6b90dcadf61da657c899f31c534feeef9698620761ec8676ae363bd` |
| [references/debug-interface-triage.md](references/debug-interface-triage.md) | verbatim | `Tool/skill/hardware-security/references/debug-interface-triage.md` | `e74f1cb8c9ad43f4c1f82a0422a958d7c9230b285ffa02dac27554e2db95f62b` |
| [references/interfaces-and-readout.md](references/interfaces-and-readout.md) | adapted | `Tool/skill/hardware-security/SKILL.md` | `549c680f36de288bd168cb1db4032271b7b403c93d19c128cf11e90f0c58c567` |
| [references/secure-boot-mapping.md](references/secure-boot-mapping.md) | adapted | `Tool/skill/hardware-security/SKILL.md` | `9a73737cf62bfc0a7453bb39c56c892b5446b2c48415ceb4378b265071799dac` |

PROVENANCE.md 自身不列自引用摘要；它不从旧库原样导入。

## 上游与许可可核项

本地旧库根 [LICENSE](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/LICENSE) 可核为 GNU GPL version 3 文本，SHA-256 `129a6bd71b26d1a0d089c6fd6e1b6a16ba0e3c27b17d0f8a3e97b0eed21b7956`。这只证明仓库的声明，不据此覆盖第三方资料或工具许可。旧 SKILL frontmatter 的 MIT/allowed-tools 等字段未当作独立许可证明迁入。

第三方内容若旧文有署名，以下原声明保留为可追溯线索；本次未联网核验上游许可、版本或链接可达性，也未找到对应第三方 LICENSE 副本，具体授权/再分发范围待核。工具网站的许可与本技能改编文本的许可分开，不编造许可结论。

## 运行检查

本次本地结构检查通过：frontmatter name 保持 hardware-evidence-review，必需章节齐全，本地 Markdown 文件链接有效，全部交付文件 SHA-256 与本表一致，无旧全局硬依赖。目录共 6 文件（含 4 份 references，其中 1 份索引）。

未接线/供电/读取/解锁任何设备；引脚、电平、时序、flash 与信任链方法保留，缺设备/测量条件保持 DEGRADED，不声称有实测值。
