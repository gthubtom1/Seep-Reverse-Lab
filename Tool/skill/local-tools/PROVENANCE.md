# local-tools 来源与交付记录

## 固定来源

旧仓库 `D:/Project/SEEP-Workbench` 仅作只读来源，固定提交为 `2d84c02d1387d78cbd735d53fa1395757539bd23`（短号 `2d84c02`）。原始 SHA-256 从 `git show <commit>:<path>` 返回的原始 blob 字节计算，不经过文本解码或换行转换；交付摘要从当前仓库落盘字节计算。

| 固定提交内路径 | 原始 SHA-256 |
| --- | --- |
| `Tool/skill/local-tools/SKILL.md` | `2775abe6646abbbcd77141f7c86749ef3578b9d41686b076da0ccbd891e1416f` |
| `Tool/scripts/tool-index.ps1` | `094d83b20c48728919468feb73a7c0ce513d286395da0ef9b705b5034e96b612` |

旧库工作副本的 SKILL 与固定 blob 相同；脚本仅换行为 CRLF，与固定 blob 按换行归一后相同。上表始终使用固定提交的 blob 摘要。未复制个人 `tools.json`、旧工具快照或其它旧系统目录。

## 改写与交付 SHA-256

本轮以当前仓库基线 `24febb8`（tag `seep-domain-integration-verified-20261128`）为基础，按**本次用户需求**补充本机控制方式元数据、显式 agent 根选择、自然语言授权和离线回归。固定旧提交仅为只读设计参考；以下新增行为不是旧 `2d84c02` 的原样复制。

| 交付文件（相对本目录） | 方式与来源 | 落盘 SHA-256 |
| --- | --- | --- |
| [SKILL.md](SKILL.md) | adapted：旧 SKILL 与当前基线；本次用户需求新增触发短语、直接增量登记授权、actual agent 根/DSH 示例、字段说明、本机 CLI/headless 与现有 MCP 策略衔接及登记后静态调查/回填的四步维护顺序；本次库存修复仅补充 JSON 深度上限/拒绝行为和平台路径比较事实 | `3bba2a7552f8946cfc0b5055145fc9259b37757a0502b88662f5226870b38829` |
| [scripts/tool-index.ps1](scripts/tool-index.ps1) | adapted：旧脚本与当前基线；本次用户需求新增平铺控制元数据、未验证入口名候选、手工依据/状态/备注及 `-AgentDir`；本次库存修复增加原始 JSON 深度保护、Depth 100 序列化及平台路径比较 | `88bca97388d84c0c7249d867ef160392d8cbfe057cd515be800a6dc1b25b369d` |
| [../../scripts/tool-index.ps1](../../scripts/tool-index.ps1) | 基线 new wrapper，本轮无需改动；原有 `@args` 已兼容全部新参数与退出码 | `4ca53923cdb0ae6a8bfa83895ea797a21343420f89781f95cb5c1132a30d6cb8` |
| [../../../setup/test_local_tools.py](../../../setup/test_local_tools.py) | adapted：基线隔离回归；本次用户需求新增元数据正反用例、显式 DSH 根、env/default 优先级与临时 HOME/USERPROFILE 保护；本次库存修复保留全部旧用例，新增 6 项行为用例/宿主 | `8ce3b3660f3c64c82302a68bb13215c628d5c8b26831f014835fe535df80af27` |

本 PROVENANCE 不包含自身摘要，避免循环。本次库存修复仅修改 `scripts/tool-index.ps1`、`SKILL.md`（必要事实调整）、`PROVENANCE.md` 与 `setup/test_local_tools.py`；兼容 wrapper 仅核验。主代理并行维护的根引导/提示词/catalog 等不计入本表，不由本子任务修改。

本轮保持 `tools.json` 版本 1 与原工具映射，沿用 `root`，仅新增平铺的 `control / controlEvidence / controlStatus / notes`。Lookup/List 传出元数据；旧字段缺失时只在内存中补默认值，管理保存才补齐。扫描仅从明确入口名给出 `unverified` 线索，不把 EXE/PY 统称 CLI，不启动程序；Add 可记录 `declared / documented / help_checked` 和依据，文档/帮助状态必须有非空依据，由调用者如实填写，不由脚本验证。主路径变化重置控制依据，已有备注/未知字段保留。

新增 `-AgentDir` 显式选择实际 agent 根（DSH 默认位置示例为 `~/.dsh`）；未传时仍为 `SEEP_AGENT_DIR` → `PI_CODING_AGENT_DIR` → `~/.pi/agent`。不改真实 profile，不创建库存数据库/服务或 MCP 管理器，不复制/分发用户 `tools.json`。SKILL 明确扫描/更新加目录即授权；任务用工具先查已有库存。本机同能力入口优先考察 CLI/headless，保留适用的 Seep MCP 优先规则，第三方 MCP 以宿主实际暴露 schema 为准。

保留原 profile 选择顺序、库存格式、只读精确 Lookup、List、显式 ScanRoot 增量扫描、Add、DryRun 和 Prune。基线兼容行为：

- 扫描在枚举子树前跳过依赖/缓存/版本库等目录，不跟随链接或 junction；路径拆分与入口排序兼容两种分隔符，保留深度和分组限额。
- 保留未知库存字段与坏 JSON/UTF-8 保护；管理错误停止，`-Json` 不混入常规提示文本。Add 仅接受文件。
- 本次修复原 `Depth 8` 截断深层未知字段：读取时排除 JSON 字符串后统计对象/数组容器深度，最多接受 100 层（含根），以保守上限保证 `ConvertTo-Json -Depth 100` 不截断。保存和 JSON 输出共用序列化函数；捕获并静默收集 warning，存在 warning 即失败。超限在管理/列表读取时明确失败，不写盘、不输出损坏 JSON；Lookup 对超限库存返回 `inventory_unreadable`。未引入外部 JSON 库。
- Add 与扫描的同路径判断共用 `StringComparison`：Windows 使用 `OrdinalIgnoreCase`，Unix 使用 `Ordinal`。同路径保留人工控制标注；更换主入口重置控制证据，保留备注/未知字段，沿用原扫描入口排序规则。
- 修复同名候选仅一项时 `also` 从数组退化为字符串的问题；切换主入口时同步路径元数据与保存状态。
- List 和扫描文案不声称工具 READY 或启动已验证；Lookup 仍只执行静态路径检查。Unix 的解释器入口检查文件可读性，直接执行入口检查执行位。
- 两份 PS1 保持 UTF-8 BOM + CRLF。

## 已执行的本地验证

基线记录为 **19/19**；上一轮本地记录为两宿主各 18 项行为测试加 1 项格式测试，共 **37/37**。本次完整保留这 37 项，每个宿主新增 6 项行为测试。Windows 本地 PowerShell `5.1.19041.6456` 与 `7.7.0` 各执行 **24/24** 项行为测试，加 **1/1** 项文件编码/换行测试，共 **49/49 通过，无跳过**。按宿主分组执行，命令如下：

```text
python setup/test_local_tools.py -k powershell_
python setup/test_local_tools.py -k pwsh_
python setup/test_local_tools.py -k ScriptFormatTests
```

本次新增覆盖：根级及工具条目的深层未知字段经 List/Add/Prune/Scan 保存后结构一致；混合对象/数组、空容器、标量、中文、转义引号及字符串括号；100 层容器边界可完整输出/保存；101 与 150 层分别在 List/Add/Prune/Scan 下明确失败、stdout 为空、库存原始 BOM/CRLF 字节及 mtime 不变；同路径 Add 保留人工依据、备注和未知字段；仅大小写不同路径在 Add/Scan 中按平台区分。旧用例继续覆盖不同主路径切换清除证据及同路径重扫保留标注。

覆盖 Lookup 精确匹配与大小写、库存缺失、无写入（字节及 mtime）、Add/更正、List、静态路径状态与合成 PE 头、禁止查询回退到 `also`、DryRun 不创建/改写库存、Prune 只标记不删除、坏 JSON/UTF-8 保护、指定目录扫描跳过依赖树、增量合并、深度/分组限额、同名候选，以及 wrapper 参数与失败退出码。

本轮新增覆盖：旧格式只读补默认元数据、根/单项未知字段保留、普通 EXE/PY 与近似名称不误报 CLI、四种方式候选全部保持未验证、手工声明/文档/帮助状态与依据、备注清空、同路径重扫保留人工依据、主入口切换重置证据、候选不覆盖主入口标注、非法枚举/缺失依据/元数据误用拒绝且不写盘，以及 `-AgentDir` 跨含空格路径转发/tilde/干跑/查询/登记和原 env/default 优先级。`mcp` 的静态路径 `ok` 不变成宿主 READY。

每个用例默认把 `SEEP_AGENT_DIR` 和 `PI_CODING_AGENT_DIR` 指向同一个临时 profile，同时把 HOME/USERPROFILE 设为临时目录；优先级用例仅对隔离环境移除/覆盖变量。命令工作目录位于临时目录，用于验证入口定位不依赖 cwd。合成程序含执行标记，测试确认标记未创建。未访问真实库存或修改真实工具。

本次未在 Linux/macOS 宿主实际执行；Unix 专用执行位与大小写敏感路径用例已写入条件分支，待对应环境运行，Windows 通过数不代表这些 Unix 分支已验证。上述验证不构成用户工具的版本、运行时、依赖、启动或功能验证；未安装工具、未联网、未改全局配置。

## 归属

保留旧 Seep 来源及固定提交定位，适用许可见当前仓库 [根 LICENSE](../../../LICENSE)。新增测试和兼容衔接遵循本仓库许可；本次未联网核验第三方来源或权利链。
