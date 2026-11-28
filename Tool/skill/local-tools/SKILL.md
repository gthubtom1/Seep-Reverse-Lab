---
name: local-tools
description: "本机工具清单与路径查询；用户说增加工具、添加工具、更新工具、扫描工具并给目录时增量登记到实际 agent 根 tools.json。记录入口目录、控制方式、依据/验证状态与备注，支持精确只读查询、列表和失效标记。"
---

# 本机工具库存

用户说“增加工具”“添加工具”“更新工具”“扫描工具”“工具清单”，询问“工具装在哪”“有没有登记某工具”“这台机器装了什么”，或要求标记失效路径时使用。纯库存维护无需进入 Lab；日常编码/工程任务需要工具时也可只读查已有清单（单项 `-Lookup`，需要选工具时 `-List -Json`），无需重扫。清单查询不授权领域分析或自动激活 Lab。

用户已经说“扫描/更新/增加/添加工具 + 具体目录”，就是对该目录增量登记的执行授权，直接执行，不强制 DryRun 后再次确认。用户明确要预览才使用 `-DryRun`；缺少路径或只给模糊盘符时再问，不擅自全盘，不重扫历史目录。不安装工具、不联网，不改 MCP 开关或全局配置；扫描器绝不启动发现的程序。

## 入口与库存位置

执行器随技能一起分发：[scripts/tool-index.ps1](scripts/tool-index.ps1)。先将此路径相对于本 `SKILL.md` 的目录解析为绝对路径；从任意工作目录调用时使用解析后的路径。下面示例假定当前目录为本技能目录。Windows PowerShell 5.1 使用 `powershell -NoProfile -File`，PowerShell 7（含 Linux/macOS）使用 `pwsh -NoProfile -File`。仓库兼容入口 [../../scripts/tool-index.ps1](../../scripts/tool-index.ps1) 仅转发到技能内执行器，安装技能后不依赖该 wrapper。

库存是本机 **actual agent 根目录**的 `tools.json`，按显式 `-AgentDir` → `SEEP_AGENT_DIR` → `PI_CODING_AGENT_DIR` → `~/.pi/agent` 选择。`-AgentDir` 适用于所有命令，只改变本次库存位置；不传时维持原 Pi/env 优先级。隔离 profile 可将两个变量都设为同一个绝对路径。

DSH 必须明确选择该实例实际的 `DSH_HOME` 根目录（默认 `~/.dsh`），而非仓库、技能目录或凭空追加 `agent`。例如已知该实例采用默认位置：

```powershell
powershell -NoProfile -File ./scripts/tool-index.ps1 -AgentDir '~/.dsh' -List -Json
# DSH_HOME 自定义时，将 -AgentDir 换为宿主/用户给出的实际绝对路径
powershell -NoProfile -File ./scripts/tool-index.ps1 -AgentDir 'D:\Profiles\my-dsh' -ScanRoot 'D:\Tools' -Json
```

脚本不自动猜测 DSH 实例；实例根目录无法确定时先问。`-AgentDir` 不修改环境变量或真实 profile 配置。普通 `tools.json` 属于机器/用户数据，留在 agent 根，不随项目或技能分发、升级、卸载而替换/删除；跨电脑由用户重新指定工具目录登记即可，不复制旧电脑真实路径。不写进仓库。没有库存时查询和列表不会创建目录或文件；显式登记才保存。

| 数据 | 作用 | 维护方式 |
| --- | --- | --- |
| 仓库 [tool-registry.json](../../../setup/tool-registry.json) | resolver 使用的探测规则、候选路径与版本命令；该文件属于仓库，不随独立技能安装 | 随仓库维护，条目数以当前文件为准 |
| profile 的 `tools.json` | 本机用户自装的任意工具、真实路径和扫描历史 | 用户指定文件或目录后增量维护 |

原 resolver 仍用于仓库依赖探测；本库存补充用户自己的工具。查询登记名不触发 resolver，不搜索 PATH、注册表或其它文件系统目录。未登记不代表机器未安装，库存与 resolver 结果冲突时分别报告来源和检查时间。

## 精确只读查询

```powershell
powershell -NoProfile -File ./scripts/tool-index.ps1 -Lookup ghidra -Json
```

按登记名精确匹配，不区分大小写，不接受通配符含义。只现场检查该条目的主 `path`；不探测 `also` 候选，不扫描历史 `scanRoots`。返回 `name / status / path / reason / inventory` 以及下面的目录、控制方式、依据/验证状态、可选备注；库存原始字节、时间戳及未知字段保持不变。`status/reason` 是本次路径静态检查，与保存的 `controlStatus` 分开解释。

| status | 含义与回答方式 |
| --- | --- |
| `ok` | `reason=path_checked`：主路径通过静态检查；只读检查普通文件、Windows EXE 的 PE 头、Unix 直接执行入口的执行位。PS1/JAR/PY 是需要运行时的文件入口 |
| `missing` | `reason=path_missing`：主路径已不存在，报告原登记路径 |
| `stale` | 路径无效、不是文件、类型不支持、无法读取、EXE 头无效或执行位不可用等，按 `reason` 解释 |
| `unknown` | `name_not_registered`、`inventory_missing` 或 `inventory_unreadable`，分别表示名称未登记、库存缺失、库存不可读/JSON 无效 |

**普通单工具检查不能称为“启动已验证”。** `ok` 不核实版本、运行时、依赖、插件、权限或实际功能；未运行程序。Unix 上 Windows EXE/BAT/CMD 返回不支持类型；较早 PowerShell 7 若无法取得 Unix 执行位，直接执行入口保守返回 `stale`。

## 列表、登记与扫描

```powershell
# 只显示保存的状态，不逐项现场验证，也不写盘
powershell -NoProfile -File ./scripts/tool-index.ps1 -List
powershell -NoProfile -File ./scripts/tool-index.ps1 -Json

# 用户已指定扫描/更新目录：直接增量登记；仅要求预览时另加 -DryRun
powershell -NoProfile -File ./scripts/tool-index.ps1 -ScanRoot 'D:\Tools' -Json

# 单文件登记或更正（不限 resolver 已知名称）
powershell -NoProfile -File ./scripts/tool-index.ps1 -Add ghidra -Path 'D:\Tools\Ghidra\ghidraRun.bat' -Control gui -Notes '图形入口；另找 analyzeHeadless'
# 静态阅读本地说明后回填（证据示例，使用时换成实际材料和结论）
powershell -NoProfile -File ./scripts/tool-index.ps1 -Add ghidra-headless -Path 'D:\Tools\Ghidra\support\analyzeHeadless.bat' -Control headless -ControlStatus documented -ControlEvidence '本地 support/analyzeHeadlessREADME.html，Usage 节；已阅读，未运行'

# 显式更新保存的存在/失效状态；保留记录，不删除工具或文件
powershell -NoProfile -File ./scripts/tool-index.ps1 -Prune
```

Linux/macOS 示例：`pwsh -NoProfile -File ./scripts/tool-index.ps1 -ScanRoot '/opt/user-tools' -DryRun -Json`。多个根目录在 PowerShell 会话中用 `& ./scripts/tool-index.ps1 -ScanRoot @('D:\Tools', 'E:\Reverse')`，避免跨宿主 `-File` 的数组参数解析差异。

- `-MaxDepth` 默认 3，0 只检查根目录文件；`-MaxPerDir` 默认 10，实际按扫描根下的一级工具目录分组限额，根文件另成一组。扫描按主入口相似度排序，再以完整路径稳定排序。
- `-Extension` 默认 `.exe .bat .cmd .ps1 .jar .py`；可在 PowerShell 会话传自定义数组，包含空字符串可登记无扩展名入口。扫描是候选登记，不验证启动；EXE/PY/脚本扩展名不代表 CLI。
- 扫描只进入明确指定的目录，跳过依赖树、缓存、版本库、示例/文档、常见运行时目录及链接/junction。依赖目录在枚举前剪枝；路径拆分、分组和排序兼容 `/` 与 `\`。目录内的隐藏项不枚举。
- 只得到模糊盘符时先明确具体目录，不自行扩大为全盘扫描。没有被指定的根目录不扫描；历史 `scanRoots` 不会自动重扫。
- 合并保留旧条目与扫描根历史、未知字段和备注；同名候选写入 `also`，排序明显更像主入口时可更换主路径。`-Add` 可以显式更正主路径。同路径重扫/登记保留已有控制标注；路径比较在 Windows 忽略大小写，在 Unix 区分大小写。主路径变化则重新生成未验证线索，不沿用旧入口的控制证据；备注保留，使用时核对是否仍适用。
- 保存字段 `state=ok` 仅为登记/Prune 时路径存在的记录；`-List` 展示保存值。`-Prune` 只更新存在/失效状态，不执行 Lookup 的静态类型检查，不清理库存记录。
- `-DryRun` 可用于扫描、Add 和 Prune：只在内存预览，不新建 profile、不改库存。`-Json` 输出可直接解析的 JSON；错误仍用退出码判断。
- 坏 JSON、无效 UTF-8 或根结构不是工具映射时，管理操作失败并保留原库存，禁止用空表覆盖。JSON 支持最多 100 层对象/数组容器（含根，字符串中的括号不计）；保存和 JSON 输出使用 `Depth 100`。超限在读取时明确拒绝，序列化警告转为失败，不向 stdout 混入警告或截断结构，原库存字节和时间戳不变。修复前先保留原件；Lookup 对不可读或超限库存返回 `inventory_unreadable`。

## 控制方式与使用顺序

沿用库存版本 1 和原有 `tools` 映射，只扩展每条记录的平铺字段：

| 字段 | 含义 |
| --- | --- |
| `root` | 主入口 `path` 的所在目录，沿用旧字段；与历史 `scanRoot` 区分 |
| `control` | `cli / headless / mcp / gui / unknown`，当前主入口的一种控制方式 |
| `controlEvidence` | 判断依据；默认 `not_assessed`，入口名线索为 `entry_name_candidate: <名称>`，手工声明默认 `manual_declaration`；可填本地文档路径/章节或已取得的帮助输出来源和结论 |
| `controlStatus` | `unverified` 未验证（含文件名候选）；`declared` 手工声明；`documented` 已静态核对本地说明；`help_checked` 已按说明核对帮助输出。后两项必须提供非空依据，均不代表实际功能/依赖或 MCP 连接已验证 |
| `notes` | 可选自由文本备注；`-Notes ''` 可清空 |

`-Add <名> -Path <文件>` 可附 `-Control`、`-ControlStatus`、`-ControlEvidence`、`-Notes`；其中 `-ControlStatus`、`-ControlEvidence` 必须与 `-Control` 一起传。给出 `-Control` 而不指定状态时默认 `declared`，这是调用者声明，脚本不替调用者验证证据。只改备注时可不传 `-Control`。仍需给 `-Path`，防止无意更改其它入口。

旧记录缺字段时 Lookup/List 在内存中补 `unknown / not_assessed / unverified` 与可从主路径解析的 `root`，不写盘；显式管理操作保存时才补齐。`-List -Json`（或单独 `-Json`）保留原映射和未知字段，并传出这些元数据；文本 List/Lookup 同样显示目录、方式、状态、依据和已有备注。

扫描器只按完整词段 `cli/headless/mcp/gui`（以 `-_.` 分隔）或明确入口名 `analyzeHeadless` 给出未验证候选；普通 EXE/PY/JAR/BAT 不推断为 CLI，也不因 EXE 的静态 PE 检查通过而改变方式状态。文件名线索不能当作验证。查询旧记录也不会擅自按文件名升级状态。

登记维护按以下顺序尽力完成，不能只返回一堆 `unknown` 就结束：

1. 用户扫描、增加或更新目录后，对照已有清单，找出本次新增或主路径变化的工具；只在用户给定范围内调查，不要求每次查询重查所有已记录工具。
2. 静态查看这些工具的本地说明与入口，先找 CLI/headless；已知 GUI 也应查看是否有更合适的控制入口。扫描器跳过 `support/docs` 等目录只是为减少噪音，不证明入口不存在；必要时可在明确的工具目录内针对性查看，例如 Ghidra 的 `support/analyzeHeadless` 及其说明，不扩大为全盘扫描。
3. 静态材料不足且确有必要时，仅按本地文档明确给出的帮助命令，在当前任务授权范围内核对输出；不盲跑所有程序，不凭文件名编造已验证结论。
4. 将有依据的控制方式、来源和适当状态通过既有 `-Add` 回填；发现更合适入口时用 Add 更正主路径或另名登记。尽力调查后仍无法确定的才保留 `unknown`/未验证候选，并在备注说明未确定项。此流程由智能体完成，不增加扫描器或解析器后端。

工程需要工具时先查已有清单，保留适用的 Seep MCP 优先策略；在本机同能力工具中先找 CLI/headless，再考虑其它方式。控制方式未知或仅有候选线索时，先静态查看对应入口与本地说明，确认支持的调用方式；必要时在当前任务授权范围内按说明调用明确的帮助命令，取得输出后通过 Add 回填依据/状态。不得盲目给所有程序执行 `--help`，不得把名称猜测标为 `documented/help_checked`。扫描/List/Lookup/Prune 本身永不执行工具。

用户已连接的第三方 MCP 可按任务使用，以宿主真实暴露的 schema 和实际调用结果为准。库存 `control=mcp` 即使有说明/帮助依据也不代表宿主已连接或 READY；不管理 MCP 开关、不自动安装、不伪造 schema，不添加 MCP 执行封装或服务。库存只提供路径与使用线索。

## 静态版本盘点与交接

用户提供版本清单、版本文件、截图或已有导出时，记录工具名、登记路径、声称版本、来源文件/字段、采集时间、原始制品 SHA-256（有文件时）和未核实项。路径检查不能确认软件版本；只有静态材料时明确标为“来源声称/静态观察”，启动与功能状态写 `not_tested`。相互矛盾的版本来源分别保留，不用库存 `state` 替代证据。

正式交接可沿用 [case-evidence-review 的本地证据格式](../case-evidence-review/references/case-format.md)，关联 Evidence、原始产物与报告；小型盘点也可直接交付带来源的表格。该参考按需读取，库存操作不依赖案件系统或旧全局 ops 文档。

## 本地验证与来源

隔离回归入口为仓库 [setup/test_local_tools.py](../../../setup/test_local_tools.py)，仅构造临时 profile 和合成工具文件，同时设置 `SEEP_AGENT_DIR` 与 `PI_CODING_AGENT_DIR`；根目录优先级用例仅在临时 HOME/USERPROFILE 下移除或覆盖变量，包含显式 DSH 根选择。源码提交、原始字节摘要和交付摘要见 [PROVENANCE.md](PROVENANCE.md)。
