# local-tools 来源与交付记录

## 固定来源

旧仓库 `D:/Project/SEEP-Workbench` 仅作只读来源，固定提交为 `2d84c02d1387d78cbd735d53fa1395757539bd23`（短号 `2d84c02`）。原始 SHA-256 从 `git show <commit>:<path>` 返回的原始 blob 字节计算，不经过文本解码或换行转换；交付摘要从当前仓库落盘字节计算。

| 固定提交内路径 | 原始 SHA-256 |
| --- | --- |
| `Tool/skill/local-tools/SKILL.md` | `2775abe6646abbbcd77141f7c86749ef3578b9d41686b076da0ccbd891e1416f` |
| `Tool/scripts/tool-index.ps1` | `094d83b20c48728919468feb73a7c0ce513d286395da0ef9b705b5034e96b612` |

旧库工作副本的 SKILL 与固定 blob 相同；脚本仅换行为 CRLF，与固定 blob 按换行归一后相同。上表始终使用固定提交的 blob 摘要。未复制个人 `tools.json`、旧工具快照或其它旧系统目录。

## 改写与交付 SHA-256

| 交付文件（相对本目录） | 方式与来源 | 落盘 SHA-256 |
| --- | --- | --- |
| [SKILL.md](SKILL.md) | adapted：旧 SKILL；改用技能内执行器，移除固定工具数量与旧快照/缺失 ops 依赖，补充静态版本交接与现有证据格式链接 | `9fd15a80187f625b4ab575c70ba23aa8cc619a7f029eead2ebec41fc4c1b6295` |
| [scripts/tool-index.ps1](scripts/tool-index.ps1) | adapted：旧 `Tool/scripts/tool-index.ps1`；将实现随技能分发 | `6fc8caf71cb9694e66a88dac4d4e1fc299c948173819be95be1d756275920d1c` |
| [../../scripts/tool-index.ps1](../../scripts/tool-index.ps1) | new：仅相对定位技能内脚本、转发参数和退出码的兼容 wrapper | `4ca53923cdb0ae6a8bfa83895ea797a21343420f89781f95cb5c1132a30d6cb8` |
| [../../../setup/test_local_tools.py](../../../setup/test_local_tools.py) | new：标准库隔离回归测试，全部使用合成文件 | `cc4e6c2f83a1b82eef97a6c21c66b2d0f9a07d98e27910769866b8afb7cd7bdc` |

本 PROVENANCE 不包含自身摘要，避免循环。未修改 catalog、全局文档、技能计数、resolver、注册表或主任务核验入口。

保留原 profile 选择顺序、库存格式、只读精确 Lookup、List、显式 ScanRoot 增量扫描、Add、DryRun 和 Prune。具体适配：

- 扫描在枚举子树前跳过依赖/缓存/版本库等目录，不跟随链接或 junction；路径拆分与入口排序兼容两种分隔符，保留深度和分组限额。
- 保留未知库存字段与坏 JSON/UTF-8 保护；管理错误停止，`-Json` 不混入常规提示文本。Add 仅接受文件。
- 修复同名候选仅一项时 `also` 从数组退化为字符串的问题；切换主入口时同步路径元数据与保存状态。
- List 和扫描文案不声称工具 READY 或启动已验证；Lookup 仍只执行静态路径检查。Unix 的解释器入口检查文件可读性，直接执行入口检查执行位。
- 两份 PS1 保持 UTF-8 BOM + CRLF。

## 已执行的本地验证

命令：`python setup/test_local_tools.py`。Windows 本地 PowerShell `5.1.19041.6456` 与 `7.7.0` 各执行同一套 9 项行为测试，加 1 项文件编码/换行测试，共 **19/19 通过，无跳过**。

覆盖 Lookup 精确匹配与大小写、库存缺失、无写入（字节及 mtime）、Add/更正、List、静态路径状态与合成 PE 头、禁止查询回退到 `also`、DryRun 不创建/改写库存、Prune 只标记不删除、坏 JSON/UTF-8 保护、指定目录扫描跳过依赖树、增量合并、深度/分组限额、同名候选，以及 wrapper 参数与失败退出码。每个用例同时把 `SEEP_AGENT_DIR` 和 `PI_CODING_AGENT_DIR` 指向同一个临时 profile；命令工作目录位于临时目录，用于验证入口定位不依赖 cwd。合成程序含执行标记，测试确认标记未创建。

本次未在 Linux/macOS 宿主实际执行；Unix 专用执行位用例已写入条件分支，待对应环境运行。上述验证不构成用户工具的版本、运行时、依赖、启动或功能验证；未安装工具、未联网、未改全局配置。

## 归属

保留旧 Seep 来源及固定提交定位，适用许可见当前仓库 [根 LICENSE](../../../LICENSE)。新增测试和兼容衔接遵循本仓库许可；本次未联网核验第三方来源或权利链。
