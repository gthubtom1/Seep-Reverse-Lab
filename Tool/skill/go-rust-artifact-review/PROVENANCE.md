# 来源与迁移记录

旧库：`D:/Project/SEEP-Workbench`（只读）。固定提交：`2d84c02d1387d78cbd735d53fa1395757539bd23`（用户指定 `2d84c02`）。
目标：`Tool/skill/go-rust-artifact-review`。旧领域：`go-rust-reverse`。现有目录名与 frontmatter name 保留；新 binary-lab-analysis 使用新稳定名称。

## 选取与改编

先阅读各旧 SKILL 与 references 索引，再选取领域方法。`verbatim` 表示原字节复制，`adapted` 表示保留方法后改写，`new` 表示依据所列旧方法编写的新辅助实现/索引。表中同时列原 SHA 和交付 SHA，二者相同才是原样迁入。

移除旧全局 journal/ops/工具索引/自举依赖；不导入全局 AGENTS、模型防拒绝指令或大型攻击载荷归档。参考内链接改为本地可解析路径。脚本默认不联网/不装工具/不运行目标。Ghidra/BN exporter 需要真实工具，不能由语法检查替代 API 烟测。

## 旧源清单

| 旧源路径 | SHA-256（提交中的原始字节） |
|---|---|
| [`Tool/skill/go-rust-reverse/SKILL.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/go-rust-reverse/SKILL.md) | `7e3758d433d47c9ac7364a530d6e82ca0002b3c03561c955fd448e5c71648d88` |
| [`Tool/skill/go-rust-reverse/references/ctfskills-ctf-reverse-languages-compiled.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/go-rust-reverse/references/ctfskills-ctf-reverse-languages-compiled.md) | `48512a1fa08ae2fb26cd1c4a9111d8221312940e97fa898778306eb1909ddd94` |
| [`Tool/skill/go-rust-reverse/references/go-pclntab-version-evidence.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/go-rust-reverse/references/go-pclntab-version-evidence.md) | `9c08c18d52999eac289fe251b94693fb8ed76a704d83b41aa1fab3735ca60471` |
| [`Tool/skill/go-rust-reverse/references/go-rust-notes.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/go-rust-reverse/references/go-rust-notes.md) | `661c71d7082d611fb969ecbc35f3301aceb1da15933a89313000088b0d599b64` |
| [`Tool/skill/go-rust-reverse/references/rust-v0-symbol-identity.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/go-rust-reverse/references/rust-v0-symbol-identity.md) | `df80124f80c050218186e948a4c8fd6f127dd9fb07001693952789b54902b9ed` |

## 交付文件与摘要

| 本地文件 | 迁移方式 | 旧源路径 | SHA-256（交付原始字节） |
|---|---|---|---|
| [SKILL.md](SKILL.md) | adapted | `Tool/skill/go-rust-reverse/SKILL.md` | `fe5863aba81693cd4d34d40fb33df96fc91d301941999630c9a6c2004ef4b2f6` |
| [references/_index.md](references/_index.md) | new local index | `Tool/skill/go-rust-reverse/SKILL.md` | `9d4102976a94e2fd1a3aac87215698521cc2d67c4945665a1b1137bcdcb7e222` |
| [references/compiled-language-methods.md](references/compiled-language-methods.md) | adapted | `Tool/skill/go-rust-reverse/references/ctfskills-ctf-reverse-languages-compiled.md` | `e0001344e70cec12cced9c5590a7968276a2aba3b09c517fc405e53934492058` |
| [references/go-pclntab-version-evidence.md](references/go-pclntab-version-evidence.md) | verbatim | `Tool/skill/go-rust-reverse/references/go-pclntab-version-evidence.md` | `9c08c18d52999eac289fe251b94693fb8ed76a704d83b41aa1fab3735ca60471` |
| [references/go-rust-notes.md](references/go-rust-notes.md) | verbatim | `Tool/skill/go-rust-reverse/references/go-rust-notes.md` | `661c71d7082d611fb969ecbc35f3301aceb1da15933a89313000088b0d599b64` |
| [references/rust-v0-symbol-identity.md](references/rust-v0-symbol-identity.md) | verbatim | `Tool/skill/go-rust-reverse/references/rust-v0-symbol-identity.md` | `df80124f80c050218186e948a4c8fd6f127dd9fb07001693952789b54902b9ed` |

PROVENANCE.md 自身不列自引用摘要；它不从旧库原样导入。

## 上游与许可可核项

本地旧库根 [LICENSE](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/LICENSE) 可核为 GNU GPL version 3 文本，SHA-256 `129a6bd71b26d1a0d089c6fd6e1b6a16ba0e3c27b17d0f8a3e97b0eed21b7956`。这只证明仓库的声明，不据此覆盖第三方资料或工具许可。旧 SKILL frontmatter 的 MIT/allowed-tools 等字段未当作独立许可证明迁入。

第三方内容若旧文有署名，以下原声明保留为可追溯线索；本次未联网核验上游许可、版本或链接可达性，也未找到对应第三方 LICENSE 副本，具体授权/再分发范围待核。工具网站的许可与本技能改编文本的许可分开，不编造许可结论。

旧文件署名（仅转述，未重新核证）：

`<!-- Attribution: distilled from ljagiello/ctf-skills @ 20d182d9377f0467830f314bb0f843cae4dbf55e (MIT License). Reorganized for NEW-SEP reference use. -->`

旧源中保留的上游链接线索（离线提取，许可/可达性待核）：

- https://github.com/golang/go/blob/master/src/cmd/compile/abi-internal.md
- https://github.com/golang/go/blob/master/src/debug/gosym/pclntab.go
- https://github.com/goretk/redress
- https://github.com/luser/rustfilt/blob/master/README.md
- https://github.com/mandiant/GoReSym
- https://github.com/mandiant/GoReSym/blob/master/README.md
- https://github.com/rust-lang/rust/blob/main/src/doc/rustc/src/symbol-mangling/v0.md
- https://github.com/rust-lang/rustc-demangle/blob/main/README.md

## 运行检查

本次本地结构检查通过：frontmatter name 保持 go-rust-artifact-review，必需章节齐全，本地 Markdown 文件链接有效，全部交付文件 SHA-256 与本表一致，无旧全局硬依赖。目录共 7 文件（含 5 份 references，其中 1 份索引）。

未运行真实 Go/Rust 目标或符号恢复工具；ABI、布局和符号恢复按具体构建校验，缺工具/匹配符号时 DEGRADED。
