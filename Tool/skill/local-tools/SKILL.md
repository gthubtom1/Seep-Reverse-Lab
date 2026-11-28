---
name: local-tools
description: "查询本机用户自装工具的登记名与路径，按用户指定目录预览或增量扫描登记，支持单项登记、列表和失效标记。独立库存与工具 resolver 注册表互补；路径检查不代表启动已验证。"
---

# 本机工具库存

用户询问“工具装在哪”“有没有登记某工具”“这台机器装了什么”，或要求扫描、补登记、标记失效路径时使用。这是日常本地库存能力，无需进入领域实验模式。只处理用户指定的路径与库存元数据，不安装工具、不联网、不改全局配置，也不执行登记的程序。

## 入口与库存位置

执行器随技能一起分发：[scripts/tool-index.ps1](scripts/tool-index.ps1)。先将此路径相对于本 `SKILL.md` 的目录解析为绝对路径；从任意工作目录调用时使用解析后的路径。下面示例假定当前目录为本技能目录。Windows PowerShell 5.1 使用 `powershell -NoProfile -File`，PowerShell 7（含 Linux/macOS）使用 `pwsh -NoProfile -File`。仓库兼容入口 [../../scripts/tool-index.ps1](../../scripts/tool-index.ps1) 仅转发到技能内执行器，安装技能后不依赖该 wrapper。

库存位于 `<agent 根目录>/tools.json`，按 `SEEP_AGENT_DIR` → `PI_CODING_AGENT_DIR` → `~/.pi/agent` 选择根目录。隔离 profile 应将两个变量都设为同一个绝对路径。库存不随技能迁移，不复制个人真实 `tools.json`，不写进仓库。没有库存时查询和列表不会创建目录或文件；显式登记才保存。

| 数据 | 作用 | 维护方式 |
| --- | --- | --- |
| 仓库 [tool-registry.json](../../../setup/tool-registry.json) | resolver 使用的探测规则、候选路径与版本命令；该文件属于仓库，不随独立技能安装 | 随仓库维护，条目数以当前文件为准 |
| profile 的 `tools.json` | 本机用户自装的任意工具、真实路径和扫描历史 | 用户指定文件或目录后增量维护 |

原 resolver 仍用于仓库依赖探测；本库存补充用户自己的工具。查询登记名不触发 resolver，不搜索 PATH、注册表或其它文件系统目录。未登记不代表机器未安装，库存与 resolver 结果冲突时分别报告来源和检查时间。

## 精确只读查询

```powershell
powershell -NoProfile -File ./scripts/tool-index.ps1 -Lookup ghidra -Json
```

按登记名精确匹配，不区分大小写，不接受通配符含义。只现场检查该条目的主 `path`；不探测 `also` 候选，不扫描历史 `scanRoots`。返回 `name / status / path / reason / inventory`，库存原始字节、时间戳及未知字段保持不变。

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

# 用户指定目录：先预览，再按已授权范围增量登记
powershell -NoProfile -File ./scripts/tool-index.ps1 -ScanRoot 'D:\Tools' -DryRun -Json
powershell -NoProfile -File ./scripts/tool-index.ps1 -ScanRoot 'D:\Tools'

# 单文件登记或更正（不限 resolver 已知名称）
powershell -NoProfile -File ./scripts/tool-index.ps1 -Add ghidra -Path 'D:\Tools\Ghidra\ghidraRun.bat'

# 显式更新保存的存在/失效状态；保留记录，不删除工具或文件
powershell -NoProfile -File ./scripts/tool-index.ps1 -Prune
```

Linux/macOS 示例：`pwsh -NoProfile -File ./scripts/tool-index.ps1 -ScanRoot '/opt/user-tools' -DryRun -Json`。多个根目录在 PowerShell 会话中用 `& ./scripts/tool-index.ps1 -ScanRoot @('D:\Tools', 'E:\Reverse')`，避免跨宿主 `-File` 的数组参数解析差异。

- `-MaxDepth` 默认 3，0 只检查根目录文件；`-MaxPerDir` 默认 10，实际按扫描根下的一级工具目录分组限额，根文件另成一组。扫描按主入口相似度排序，再以完整路径稳定排序。
- `-Extension` 默认 `.exe .bat .cmd .ps1 .jar .py`；可在 PowerShell 会话传自定义数组，包含空字符串可登记无扩展名入口。扫描是候选登记，不验证启动。
- 扫描只进入明确指定的目录，跳过依赖树、缓存、版本库、示例/文档、常见运行时目录及链接/junction。依赖目录在枚举前剪枝；路径拆分、分组和排序兼容 `/` 与 `\`。目录内的隐藏项不枚举。
- 只得到模糊盘符时先明确具体目录，不自行扩大为全盘扫描。没有被指定的根目录不扫描；历史 `scanRoots` 不会自动重扫。
- 合并保留旧条目与扫描根历史；同名候选写入 `also`，排序明显更像主入口时可更换主路径。`-Add` 可以显式更正主路径。
- 保存字段 `state=ok` 仅为登记/Prune 时路径存在的记录；`-List` 展示保存值。`-Prune` 只更新存在/失效状态，不执行 Lookup 的静态类型检查，不清理库存记录。
- `-DryRun` 可用于扫描、Add 和 Prune：只在内存预览，不新建 profile、不改库存。`-Json` 输出可直接解析的 JSON；错误仍用退出码判断。
- 坏 JSON、无效 UTF-8 或根结构不是工具映射时，管理操作失败并保留原库存，禁止用空表覆盖。修复前先保留原件；Lookup 返回 `inventory_unreadable`。

## 静态版本盘点与交接

用户提供版本清单、版本文件、截图或已有导出时，记录工具名、登记路径、声称版本、来源文件/字段、采集时间、原始制品 SHA-256（有文件时）和未核实项。路径检查不能确认软件版本；只有静态材料时明确标为“来源声称/静态观察”，启动与功能状态写 `not_tested`。相互矛盾的版本来源分别保留，不用库存 `state` 替代证据。

正式交接可沿用 [case-evidence-review 的本地证据格式](../case-evidence-review/references/case-format.md)，关联 Evidence、原始产物与报告；小型盘点也可直接交付带来源的表格。该参考按需读取，库存操作不依赖案件系统或旧全局 ops 文档。

## 本地验证与来源

隔离回归入口为仓库 [setup/test_local_tools.py](../../../setup/test_local_tools.py)，仅构造临时 profile 和合成工具文件，同时设置 `SEEP_AGENT_DIR` 与 `PI_CODING_AGENT_DIR`。源码提交、原始字节摘要和交付摘要见 [PROVENANCE.md](PROVENANCE.md)。
