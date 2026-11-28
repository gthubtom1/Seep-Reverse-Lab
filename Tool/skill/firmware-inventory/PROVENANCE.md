# 来源与迁移记录

旧库：`D:/Project/SEEP-Workbench`（只读）。固定提交：`2d84c02d1387d78cbd735d53fa1395757539bd23`（用户指定 `2d84c02`）。
目标：`Tool/skill/firmware-inventory`。旧领域：`firmware-pentest`。现有目录名与 frontmatter name 保留；新 binary-lab-analysis 使用新稳定名称。

## 选取与改编

先阅读各旧 SKILL 与 references 索引，再选取领域方法。`verbatim` 表示原字节复制，`adapted` 表示保留方法后改写，`new` 表示依据所列旧方法编写的新辅助实现/索引。表中同时列原 SHA 和交付 SHA，二者相同才是原样迁入。

移除旧全局 journal/ops/工具索引/自举依赖；不导入全局 AGENTS、模型防拒绝指令或大型攻击载荷归档。参考内链接改为本地可解析路径。脚本默认不联网/不装工具/不运行目标。Ghidra/BN exporter 需要真实工具，不能由语法检查替代 API 烟测。

## 旧源清单

| 旧源路径 | SHA-256（提交中的原始字节） |
|---|---|
| [`Tool/skill/firmware-pentest/SKILL.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/firmware-pentest/SKILL.md) | `d7ec6be95bd3a6b646df15bea5221fc478860461ea15a1fbe46c748de440f943` |
| [`Tool/skill/firmware-pentest/references/distilled-rehosting-assumptions.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/firmware-pentest/references/distilled-rehosting-assumptions.md) | `3590e6455445ed5084b1733e1e571fbf7693d3d899a8713463bb9b6df1a22650` |
| [`Tool/skill/firmware-pentest/references/emba-automated-analysis.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/firmware-pentest/references/emba-automated-analysis.md) | `fa4a933cb9920b259d4399cd9aa3dac569ca8b818291c179e5854803f0cc08f9` |
| [`Tool/skill/firmware-pentest/references/emulation-and-fuzz.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/firmware-pentest/references/emulation-and-fuzz.md) | `e5760bb6c7b48fb561226163f6642c528afed3ba79ee62f412e3482bff4447c3` |
| [`Tool/skill/firmware-pentest/references/extraction-methodology.md`](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/Tool/skill/firmware-pentest/references/extraction-methodology.md) | `218610a581207c91d49b4cfb8280ae0b4fb8c1e33fa945b87f9c679e0daac61b` |

## 交付文件与摘要

| 本地文件 | 迁移方式 | 旧源路径 | SHA-256（交付原始字节） |
|---|---|---|---|
| [SKILL.md](SKILL.md) | adapted | `Tool/skill/firmware-pentest/SKILL.md` | `20827fd37344699219f33cc24ebf22009b8db60fa3691f4983d1a7990e62f387` |
| [references/_index.md](references/_index.md) | new local index | `Tool/skill/firmware-pentest/SKILL.md` | `b660449dbea5035f985b184f247a330f01464fdb1d55c960f7bcd083b285dcd4` |
| [references/distilled-rehosting-assumptions.md](references/distilled-rehosting-assumptions.md) | verbatim | `Tool/skill/firmware-pentest/references/distilled-rehosting-assumptions.md` | `3590e6455445ed5084b1733e1e571fbf7693d3d899a8713463bb9b6df1a22650` |
| [references/emba-automated-analysis.md](references/emba-automated-analysis.md) | adapted | `Tool/skill/firmware-pentest/references/emba-automated-analysis.md` | `1601f0e19a85473370d9926fb7e85daa5467a18fb7bab0afe9f927730b4384f7` |
| [references/emulation-and-fuzz.md](references/emulation-and-fuzz.md) | adapted | `Tool/skill/firmware-pentest/references/emulation-and-fuzz.md` | `b15452472793fd65299b873e9177c7554a7f5eac97052619a0f8e735bc67bb4b` |
| [references/extraction-methodology.md](references/extraction-methodology.md) | adapted | `Tool/skill/firmware-pentest/references/extraction-methodology.md` | `62ef9542aa0bd5c521c456471454b836f50cf015d8d8be36c2b6e4b18c153002` |

PROVENANCE.md 自身不列自引用摘要；它不从旧库原样导入。

## 上游与许可可核项

本地旧库根 [LICENSE](https://github.com/gthubtom1/SEEP-Workbench/blob/2d84c02d1387d78cbd735d53fa1395757539bd23/LICENSE) 可核为 GNU GPL version 3 文本，SHA-256 `129a6bd71b26d1a0d089c6fd6e1b6a16ba0e3c27b17d0f8a3e97b0eed21b7956`。这只证明仓库的声明，不据此覆盖第三方资料或工具许可。旧 SKILL frontmatter 的 MIT/allowed-tools 等字段未当作独立许可证明迁入。

第三方内容若旧文有署名，以下原声明保留为可追溯线索；本次未联网核验上游许可、版本或链接可达性，也未找到对应第三方 LICENSE 副本，具体授权/再分发范围待核。工具网站的许可与本技能改编文本的许可分开，不编造许可结论。

旧源中保留的上游链接线索（离线提取，许可/可达性待核）：

- http://192.168.0.1/
- http://attacker/x;sh
- https://e-m-b-a.github.io/emba/
- https://fccid.io/?q=$FCC_ID
- https://github.com/AFLplusplus/AFLplusplus
- https://github.com/Gallopsled/pwntools
- https://github.com/ReFirmLabs/binwalk
- https://github.com/attify/firmware-analysis-toolkit
- https://github.com/attify/firmware-analysis-toolkit.git
- https://github.com/e-m-b-a/emba
- https://github.com/e-m-b-a/emba.git
- https://github.com/e-m-b-a/emba/blob/master/README.md
- https://github.com/e-m-b-a/emba/wiki
- https://github.com/ehlers/unyaffs2
- https://github.com/firmadyne/firmadyne
- https://github.com/firmadyne/firmadyne.git
- https://github.com/jtpereyda/boofuzz
- https://github.com/onekey-sec/ubi_reader
- https://github.com/onekey-sec/unblob
- https://github.com/sviehb/jefferson
- https://raw.githubusercontent.com/firmadyne/firmadyne/master/README.md
- https://scriptingxss.gitbook.io/firmware-security-testing-methodology
- https://www.qemu.org/docs/master/user/main.html

## 运行检查

本次本地结构检查通过：frontmatter name 保持 firmware-inventory，必需章节齐全，本地 Markdown 文件链接有效，全部交付文件 SHA-256 与本表一致，无旧全局硬依赖。目录共 7 文件（含 5 份 references，其中 1 份索引）。

未提取实际固件、挂载镜像、启动 QEMU/服务或 fuzz 目标；提取方法与 rehosting/fuzz 资格分开，具体缺工具/外设时 DEGRADED。
