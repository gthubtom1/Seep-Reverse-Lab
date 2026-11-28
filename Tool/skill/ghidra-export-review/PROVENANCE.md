# 来源与迁移记录

旧库：`D:/Project/SEEP-Workbench`（只读）。固定提交：`2d84c02d1387d78cbd735d53fa1395757539bd23`（用户指定 `2d84c02`）。
目标：`Tool/skill/ghidra-export-review`。旧领域：`ghidra-reverse`。现有目录名与 frontmatter name 保留；新 binary-lab-analysis 使用新稳定名称。

## 选取与改编

先阅读各旧 SKILL 与 references 索引，再选取领域方法。`verbatim` 表示原字节复制，`adapted` 表示保留方法后改写，`new` 表示依据所列旧方法编写的新辅助实现/索引。表中同时列原 SHA 和交付 SHA，二者相同才是原样迁入。

移除旧全局 journal/ops/工具索引/自举依赖；不导入全局 AGENTS、模型防拒绝指令或大型攻击载荷归档。参考内链接改为本地可解析路径。脚本默认不联网/不装工具/不运行目标。Ghidra/BN exporter 需要真实工具，不能由语法检查替代 API 烟测。

## 旧源清单

| 旧源路径 | SHA-256（提交中的原始字节） |
|---|---|
| [`Tool/skill/ghidra-reverse/SKILL.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/ghidra-reverse/SKILL.md) | `fb022193d3a06397d930872831de9fb61509163f6101d5a777d311982bd4f4a4` |
| [`Tool/skill/ghidra-reverse/references/ghidra-cheatsheet.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/ghidra-reverse/references/ghidra-cheatsheet.md) | `bd6fb357f9441f3657dff868d9b9a58db7d9f47d7220e5f8839e4c67276cdd1a` |

## 交付文件与摘要

| 本地文件 | 迁移方式 | 旧源路径 | SHA-256（交付原始字节） |
|---|---|---|---|
| [SKILL.md](SKILL.md) | adapted | `Tool/skill/ghidra-reverse/SKILL.md` | `79d32e3ddc5a4f2e9dae8a91629dd0c431ede2ce96ee2ca9ec3e6333d7b7b9a6` |
| [references/_index.md](references/_index.md) | new local index | `Tool/skill/ghidra-reverse/SKILL.md` | `0b3546dd0584561dd27fff46ee37c7a7478ea91555deb953cfc940784514cfa6` |
| [references/decompile-validation.md](references/decompile-validation.md) | adapted | `Tool/skill/ghidra-reverse/SKILL.md` | `ebad0de4fb7e123c2a1f882639c883fd065823bbf48ee0ace3917d515b1101d5` |
| [references/ghidra-cheatsheet.md](references/ghidra-cheatsheet.md) | verbatim | `Tool/skill/ghidra-reverse/references/ghidra-cheatsheet.md` | `bd6fb357f9441f3657dff868d9b9a58db7d9f47d7220e5f8839e4c67276cdd1a` |
| [references/headless-api.md](references/headless-api.md) | adapted | `Tool/skill/ghidra-reverse/SKILL.md` | `5ccf8ee9dbec17544213a50c0d0336f7313a7c26dfe6af41e1acffdf75dd366b` |
| [scripts/ExportFunctions.java](scripts/ExportFunctions.java) | new Ghidra Java exporter; synthetic static headless smoke passed | `Tool/skill/ghidra-reverse/SKILL.md` | `9f2bdbd7d08e83785b8a53855676eff9ac678bbdb79592a7151b78b6a0b4a2f1` |

PROVENANCE.md 自身不列自引用摘要；它不从旧库原样导入。

## 上游与许可可核项

本地旧库根 [LICENSE](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/LICENSE) 可核为 GNU GPL version 3 文本，SHA-256 `129a6bd71b26d1a0d089c6fd6e1b6a16ba0e3c27b17d0f8a3e97b0eed21b7956`。这只证明仓库的声明，不据此覆盖第三方资料或工具许可。旧 SKILL frontmatter 的 MIT/allowed-tools 等字段未当作独立许可证明迁入。

第三方内容若旧文有署名，以下原声明保留为可追溯线索；本次未联网核验上游许可、版本或链接可达性，也未找到对应第三方 LICENSE 副本，具体授权/再分发范围待核。工具网站的许可与本技能改编文本的许可分开，不编造许可结论。

## 运行检查

本次本地结构/链接/交付 SHA 检查通过，name 保持 ghidra-export-review；7 文件，含 4 份 references（1 索引）、1 个 Java 脚本。

实际工具：本机 Ghidra 12.1.3、JDK 21。headless 从自建单字节 C3（RET）原始文件导入，BinaryLoader、x86:LE:64:default、gcc、base=0；临时 preScript 仅 disassemble(minAddress) 并 createFunction(minAddress,"synthetic_ret")，随后真实编译/运行 ExportFunctions.java。JSONL 元数据与函数记录可解析，entry/body_max=0、name=synthetic_ret、status=ok、伪代码含 return。输入 SHA-256：ae3f4619b0413d70d3004b9131c3752153074e45725be13b9a148978895e359e。

该检查只做静态导入/反编译，没有执行输入代码。临时项目已删除；真实复杂样本、其他 CPU、MCP 与 GUI 操作未测试。
