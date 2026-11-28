# 来源与迁移记录

旧库：`D:/Project/SEEP-Workbench`（只读）。固定提交：`2d84c02d1387d78cbd735d53fa1395757539bd23`（用户指定 `2d84c02`）。
目标：`Tool/skill/binary-lab-analysis`。旧领域：`pwn-chain`。现有目录名与 frontmatter name 保留；新 binary-lab-analysis 使用新稳定名称。

## 选取与改编

先阅读各旧 SKILL 与 references 索引，再选取领域方法。`verbatim` 表示原字节复制，`adapted` 表示保留方法后改写，`new` 表示依据所列旧方法编写的新辅助实现/索引。表中同时列原 SHA 和交付 SHA，二者相同才是原样迁入。

移除旧全局 journal/ops/工具索引/自举依赖；不导入全局 AGENTS、模型防拒绝指令或大型攻击载荷归档。参考内链接改为本地可解析路径。脚本默认不联网/不装工具/不运行目标。Ghidra/BN exporter 需要真实工具，不能由语法检查替代 API 烟测。

## 旧源清单

| 旧源路径 | SHA-256（提交中的原始字节） |
|---|---|
| [`Tool/skill/pwn-chain/SKILL.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/pwn-chain/SKILL.md) | `e9c728b6daba1a76b06b3a5857ff1294571148ab493792caa5fd8886c7feabca` |
| [`Tool/skill/pwn-chain/references/defensive-msvc-stack-protection.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/pwn-chain/references/defensive-msvc-stack-protection.md) | `099b3f6d65a7e6ba660035e1f43de47760f3407df4c4d11a5e5f93c48def601a` |
| [`Tool/skill/pwn-chain/references/defensive-oob-write-root-cause.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/pwn-chain/references/defensive-oob-write-root-cause.md) | `ef80d70a19a4e78dbb6550886ace2311e76ad9253eba580d885764740bdcf2ed` |
| [`Tool/skill/pwn-chain/references/defensive-pe-cfg-verification.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/pwn-chain/references/defensive-pe-cfg-verification.md) | `64a2b8eb88814d90c6714c9234b93557f416e0341908ca2f8bd1850d09bdb833` |
| [`Tool/skill/pwn-chain/references/defensive-ubsan-arithmetic-review.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/pwn-chain/references/defensive-ubsan-arithmetic-review.md) | `879dd41e1085f56b04f463b86e39874ceab3327846059eaa9697e842919cfaea` |

## 交付文件与摘要

| 本地文件 | 迁移方式 | 旧源路径 | SHA-256（交付原始字节） |
|---|---|---|---|
| [SKILL.md](SKILL.md) | adapted | `Tool/skill/pwn-chain/SKILL.md` | `4d481667191b3564756b3314b0286e75066c24b204f6c56137f6952134b9c521` |
| [references/_index.md](references/_index.md) | new local index | `Tool/skill/pwn-chain/SKILL.md` | `e161b9b29999abfd33b336e8c114b704a8337b4acc7dfa48a2df056fe73f938c` |
| [references/crash-root-cause.md](references/crash-root-cause.md) | adapted | `Tool/skill/pwn-chain/SKILL.md` | `35da64fb6e29751b3e1f4c47fa2f9f67271a21fe7f7e8e3870f65def814c5531` |
| [references/memory-invariants.md](references/memory-invariants.md) | adapted | `Tool/skill/pwn-chain/references/defensive-oob-write-root-cause.md`<br>`Tool/skill/pwn-chain/references/defensive-ubsan-arithmetic-review.md` | `57e7fafcf7c3499cd0db2f55602aa7f7ff30cb161913460f95ab83e6f29d0f21` |
| [references/repair-regression.md](references/repair-regression.md) | adapted | `Tool/skill/pwn-chain/references/defensive-msvc-stack-protection.md`<br>`Tool/skill/pwn-chain/references/defensive-pe-cfg-verification.md` | `d016c7ebecc24c768b4d4ea754e1cda72a63a69ab1d532a3a205030c444989b1` |

PROVENANCE.md 自身不列自引用摘要；它不从旧库原样导入。

## 上游与许可可核项

本地旧库根 [LICENSE](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/LICENSE) 可核为 GNU GPL version 3 文本，SHA-256 `129a6bd71b26d1a0d089c6fd6e1b6a16ba0e3c27b17d0f8a3e97b0eed21b7956`。这只证明仓库的声明，不据此覆盖第三方资料或工具许可。旧 SKILL frontmatter 的 MIT/allowed-tools 等字段未当作独立许可证明迁入。

第三方内容若旧文有署名，以下原声明保留为可追溯线索；本次未联网核验上游许可、版本或链接可达性，也未找到对应第三方 LICENSE 副本，具体授权/再分发范围待核。工具网站的许可与本技能改编文本的许可分开，不编造许可结论。

旧源中保留的上游链接线索（离线提取，许可/可达性待核）：

- https://clang.llvm.org/docs/AddressSanitizer.html
- https://clang.llvm.org/docs/UndefinedBehaviorSanitizer.html
- https://cwe.mitre.org/data/definitions/787.html
- https://github.com/bata24/gef`
- https://github.com/niklasb/libc-database
- https://github.com/pwndbg/pwndbg
- https://learn.microsoft.com/en-us/cpp/build/reference/gs-buffer-security-check?view=msvc-170
- https://learn.microsoft.com/en-us/windows/win32/secbp/control-flow-guard

## 运行检查

本次本地结构检查通过：新 frontmatter name 为 binary-lab-analysis，必需章节齐全，本地 Markdown 文件链接有效，全部交付文件 SHA-256 与本表一致，无旧全局硬依赖。目录共 6 文件（含 4 份 references，其中 1 份索引）。

未构建/运行崩溃目标或 sanitizer harness。迁入环境识别、首次错误、内存不变量、最小化、源码修复与回归方法；未迁入武器化载荷/持久化/EDR 规避。真实崩溃复现与修复验收仍须具体自有测试环境。
