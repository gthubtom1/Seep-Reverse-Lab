# 来源与迁移记录

旧库：`D:/Project/SEEP-Workbench`（只读）。固定提交：`2d84c02d1387d78cbd735d53fa1395757539bd23`（用户指定 `2d84c02`）。
目标：`Tool/skill/dotnet-artifact-review`。旧领域：`dotnet-reverse`。现有目录名与 frontmatter name 保留；新 binary-lab-analysis 使用新稳定名称。

## 选取与改编

先阅读各旧 SKILL 与 references 索引，再选取领域方法。`verbatim` 表示原字节复制，`adapted` 表示保留方法后改写，`new` 表示依据所列旧方法编写的新辅助实现/索引。表中同时列原 SHA 和交付 SHA，二者相同才是原样迁入。

移除旧全局 journal/ops/工具索引/自举依赖；不导入全局 AGENTS、模型防拒绝指令或大型攻击载荷归档。参考内链接改为本地可解析路径。脚本默认不联网/不装工具/不运行目标。Ghidra/BN exporter 需要真实工具，不能由语法检查替代 API 烟测。

## 旧源清单

| 旧源路径 | SHA-256（提交中的原始字节） |
|---|---|
| [`Tool/skill/dotnet-reverse/SKILL.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/dotnet-reverse/SKILL.md) | `4bf117760b4570566ae22b79aa3eef9a426602a91afa63c0b0fdff04483c5d85` |
| [`Tool/skill/dotnet-reverse/references/common-workflow.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/dotnet-reverse/references/common-workflow.md) | `2da25776e246b65d9ef4d5104a3a17f40c8587e29f633a1d00bb91d561da48a7` |
| [`Tool/skill/dotnet-reverse/references/dotnet-portable-pdb-line-evidence.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/dotnet-reverse/references/dotnet-portable-pdb-line-evidence.md) | `d22c808d207e06e2aea9d6ca011327d7764ba64528a91b0b1b6bcf9141ce8f56` |
| [`Tool/skill/dotnet-reverse/references/obfuscators.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/dotnet-reverse/references/obfuscators.md) | `7e62af27d2aa4eabbe5489d6eafa35ca0e796f9e622b85b6eb7affc3f5c42dfe` |

## 交付文件与摘要

| 本地文件 | 迁移方式 | 旧源路径 | SHA-256（交付原始字节） |
|---|---|---|---|
| [SKILL.md](SKILL.md) | adapted | `Tool/skill/dotnet-reverse/SKILL.md` | `8b688cd715eb70a01ca293471d460026b4bda36cb4946a910b42fc185de40816` |
| [references/_index.md](references/_index.md) | new local index | `Tool/skill/dotnet-reverse/SKILL.md` | `586b4496c6f0047869ea03d44dfcb419e9ad4cfe6a08ad1a366a31062d178b5e` |
| [references/common-workflow.md](references/common-workflow.md) | adapted | `Tool/skill/dotnet-reverse/references/common-workflow.md` | `863cf948ceedcd21890c527114196b0b817ee07713c7f33f30d46e6defaa451d` |
| [references/dotnet-portable-pdb-line-evidence.md](references/dotnet-portable-pdb-line-evidence.md) | verbatim | `Tool/skill/dotnet-reverse/references/dotnet-portable-pdb-line-evidence.md` | `d22c808d207e06e2aea9d6ca011327d7764ba64528a91b0b1b6bcf9141ce8f56` |
| [references/obfuscators.md](references/obfuscators.md) | adapted | `Tool/skill/dotnet-reverse/references/obfuscators.md` | `516535c537d79e85c314f84263d786df45ad8ab3dece898849405e4fc6a24121` |

PROVENANCE.md 自身不列自引用摘要；它不从旧库原样导入。

## 上游与许可可核项

本地旧库根 [LICENSE](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/LICENSE) 可核为 GNU GPL version 3 文本，SHA-256 `129a6bd71b26d1a0d089c6fd6e1b6a16ba0e3c27b17d0f8a3e97b0eed21b7956`。这只证明仓库的声明，不据此覆盖第三方资料或工具许可。旧 SKILL frontmatter 的 MIT/allowed-tools 等字段未当作独立许可证明迁入。

第三方内容若旧文有署名，以下原声明保留为可追溯线索；本次未联网核验上游许可、版本或链接可达性，也未找到对应第三方 LICENSE 副本，具体授权/再分发范围待核。工具网站的许可与本技能改编文本的许可分开，不编造许可结论。

旧源中保留的上游链接线索（离线提取，许可/可达性待核）：

- https://github.com/dotnet/runtime/blob/main/docs/design/specs/PortablePdb-Metadata.md

## 运行检查

本次本地结构检查通过：frontmatter name 保持 dotnet-artifact-review，必需章节齐全，本地 Markdown 文件链接有效，全部交付文件 SHA-256 与本表一致，无旧全局硬依赖。目录共 6 文件（含 4 份 references，其中 1 份索引）。

未运行程序集、解串器或 dnSpy/ILSpy/de4dot；真实工具兼容性、IL 修改与运行回归未执行，按实际缺口 DEGRADED。
