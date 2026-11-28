# 多领域融合验证记录

验证对象是当前仓库中的融合实现。测试环境为 Windows、Node.js 24.20.0 与已安装的 Pi 1.6.0；涉及的 PowerShell 分别为 5.1 和 7.7。旧来源固定为 `SEEP-Workbench@2d84c02d1387d78cbd735d53fa1395757539bd23`，原版底座为 `Seep-Reverse-Lab@811371a`。本次没有对用户实际 Pi/DSH 环境执行安装、更新或卸载。

下列前三节保留首轮迁入时的检查规模。“系统关联补测”对应回退标签 `seep-domain-integration-verified-20261128`（`24febb8`）；后续工具增量和只读审查后的五项修复见文末。原理、复刻适配及方法深度见 [系统关联审查](ARCHITECTURE-ADAPTATION-AUDIT.md)。

## 首轮覆盖与内容完整性

- 旧库 55 个技能目录逐项映射到当前 54 个技能；旧根路由器由 softseep 承接。reconstruction 与 Craft 共用一个保留双路线的重建入口。
- 当前 catalog 包含 55 条路由（含 LAB 兜底），对应 54 个不同技能。完整列表见 [源技能覆盖清单](SOURCE-COVERAGE.md) 和 [领域路由](DOMAIN-ENTRIES.md)。
- 55 个旧入口加根控制器共 56 个 SKILL 文件摘要，已与固定提交中的 git blob 重新逐项核对，差异为 0。
- 使用完整真实源码创建临时部署副本，按原版规则展平 safe-skills；54 个技能、624 个技能文件及 3 个 runtime 文件的逐文件检查通过。临时删除迁入参考文件、篡改 runtime 均被检查器拒绝；临时目录随后清理。

## 首轮运行与兼容检查

| 检查 | 实际结果 | 证明范围 |
|---|---|---|
| 真实 catalog、CLI、route-scope、Windows PowerShell 入口 | 61 项通过 | 领域候选、原版入口、源覆盖约束、Unicode/引号/空格和兼容输出 |
| Pi/DSH 输入适配与共享规范化 | 42 项兼容断言 + 33 个测试通过 | Lab 隔离、专业替换、前缀、原始动作、快捷口令、字面量保护、状态恢复与明确后续任务 |
| 部署与 runtime 管理回归 | 22 项通过 | 缺失/旧文件、重名、摘要差异、运行时增删、受管文件备份及保留用户文件 |
| 本机工具库存 | PowerShell 5.1 / 7.7 共 19 项通过 | 指定目录扫描、DryRun、Add、Prune、Lookup 只读与损坏库存保护；均使用临时 profile 和合成文件 |
| PowerShell / Python 工具解析一致性 | 40 个工具条目一致 | 探测状态与路径发现一致；不代表工具实际工作流通过 |
| 配置生成一致性 | 两平台输出字节一致 | cordis 配置与 AGENTS 生成 |
| 既有 relay 词表提取 | 28 条同步 | 保留既有提取接口；不作为 Pi/DSH 转换是否生效的替代证据 |
| 索引再生成、语法与 diff 检查 | 通过 | 生成文件没有偏离 catalog，修改没有空白格式错误 |

Pi 官方 1.6.0 资源加载及 Lab 纪律的隔离检查使用 `packages/seep-lab/test/pi-resource-smoke.mjs`。源码与临时安装布局均实际加载 1 个扩展、54 项技能和 54 条非空描述；扩展错误及技能诊断均为 0。两种布局均在进入 Lab 后追加正确相对路径下的“多领域调度与分类”纪律，普通状态与退出后不追加。临时安装副本使用技能展平及默认目录发现。这项检查不创建模型会话、不发起模型请求，因此不能代替模型实际响应验证。

DSH 的本地宿主挂载检查返回 SKIP：`dsh` 不在当前 PATH。已验证其接线和会话处理代码；没有把这些单元测试写成真实 DSH 宿主启动通过。

## 首轮领域脚本与工具检查

19 个逆向/工程域完成 276 个本地 Markdown 链接检查、123 个交付摘要检查和 87 个固定提交旧源摘要检查；协议、IQ、DSL、重建交接及 BN 缺失降级共 19 个 CLI 场景通过。记录见各技能 `PROVENANCE.md`。

24 个应用/基础设施域完成 652 个相对链接、136 条旧源与 205 个交付摘要检查；29 组轻量检查通过，其中案件校验器 13 项回归无失败、无跳过。详细结果见 [领域迁移检查](../skill/red-team-exercise-review/references/migration-validation.md)。

Ghidra 12.1.3 / JDK 21 的实际 headless 检查使用自建单字节 RET 文件，完成静态导入、脚本编译、函数分析和反编译导出。没有执行输入代码。范围及输入摘要见 [Ghidra 来源与验证](../skill/ghidra-export-review/PROVENANCE.md)。Binary Ninja Python API 缺失，实际导出检查为 DEGRADED。

全领域内容检查为 55/55 PRESENT；工具发现结果为 35 DISCOVERED、11 MANUAL_CHECK_REQUIRED、9 DEGRADED。该次总览没有运行版本探测。缺少的注册表工具包括 aws、codeql、ffuf、gitleaks、graphviz、ida、kubectl、nmap、nuclei、semgrep、syft、trivy、yara；部分领域有现成替代路线，具体以 `domain-doctor.py --domain ...` 为准。

云账号、AD、设备、浏览器、射频、商业许可与远程目标工作流未进行端到端验证。能力内容已接入，实际项目仍需满足对应工具与输入条件。

## 复现入口

从仓库根运行：

```bash
node --test Tool/scripts/domain-route.test.cjs
npm --prefix packages/seep-lab test
python setup/test_domain_deployment.py
python setup/test_install_preservation.py
python setup/test_uninstall_ownership.py
python setup/test_case_init_links.py
python setup/test_domain_requirements.py
python -m unittest discover -s Tool/skill/case-evidence-review/tests -p 'test_*.py'
python -m unittest discover -s Tool/skill/api-security-review/tests -p 'test_*.py'
python setup/test_local_tools.py
python setup/generate-domain-index.py --check
node Tool/scripts/domain-route.cjs --check
python setup/verify-domain-deployment.py --repo-only
python Tool/scripts/domain-doctor.py --domain R26 --json
# 可选：传入本机已安装 Pi 包的根目录；不会启动模型
node packages/seep-lab/test/pi-resource-smoke.mjs <pi-coding-agent-package-root>
```

`--repo-only` 只查源码。实际 Pi 部署之后应去掉该选项，或用 `--agent-dir` 指定待验收目录；DSH 则需在实际宿主内核对动态技能注册及 Lab 行为。

## 系统关联补测（最新）

本轮以原版运行链路为基准复查，不把文件迁入或安装复制当作系统验收。修复涵盖发送前转换、Lab 状态、资源加载、前置分析到复刻、证据字段和安装归属。

| 检查 | 最新结果 | 证明范围 |
|---|---|---|
| Pi/DSH 共用运行时、闸门与三个 UI 入口 | 53 项旧断言 + 65 项测试通过 | 含 25 项独立 runtime 测试；先领取消息/组装纪律再 pre-step 的实际顺序、复制批次、稳定身份、历史重放、流式运行边界、Unicode、原快捷步骤与阶段顺序 |
| catalog / CLI / PowerShell 路由 | 64 项通过 | 原版和新增领域入口、源码与 OAuth 语境、兼容输出；候选与分数没有被阶段排序删掉 |
| 动态部署 | 32 项通过 | 全部技能下游、runtime、扩展、seep-system.md 和 AGENTS；缺项或内容差异失败 |
| 两个安装器的实际隔离执行 | 8 项通过 | 备份、同名技能及本地增补、MCP/settings/工具库存保留、成功安装凭据、备份失败不覆盖、旧标记不能认领用户追加内容 |
| 归属及两个卸载脚本实际隔离执行 | 25 项通过 | 清单、完整文件集与摘要、未知/修改版保留、Keep/DryRun/恢复、备份失败、退役 runtime 和旧 SYSTEM 完整指纹 |
| 案件校验 / API 记录比较 | 24 + 7 项通过 | 文件哈希不可用 n/a 跳过、WI/F/P 唯一、状态不虚升；API 明示 coverage_checked=false |
| 案件模板与重建下游 | 6 项通过 | 两版 PowerShell、生成布局、授权/readiness、字段衔接、篡改拒绝；47 个知识库索引链接均可达 |
| API 必要工具条件 | 2 项通过 | 无 Nuclei 的合成 Python 环境仍可用，缺失实际 Python 仍拒绝 require-tools |
| 本机工具库存 | 19 项通过 | PowerShell 5.1 / 7.7，临时 profile 与合成文件，不扫描用户工具目录 |
| 配置和 MCP 合并 | 通过 | Python/PowerShell 产物字节一致，用户 MCP 条目/token/包保留；坏 JSON 拒绝覆盖当时只覆盖 Python 合并器，PowerShell 遗漏见文末五项修复 |

官方 Pi 1.6.0 源码布局和临时安装布局各加载 **1 个扩展、54 项技能、54 条非空描述**，扩展错误和技能诊断均为 **0**。通过公开 `ExtensionRunner` 接到实际 OpenAI/Google SDK 的本地 fetch 桩，两布局共捕获 **68 份最终序列化请求体**，检查输入、context、provider hook 和实际正文的连接。没有启动真实模型，网络请求为 0；这项结果不能解释成真实模型已经执行全部领域任务。

DSH 只读核对了官方 `deepseek-ai/deepseek-harness@4b399c39a6d1479cd84ca591b4d7c88e24d38a96`。确认原生消息稳定 id、本步批次以及 claim → assemble → pre-step 顺序，测试按该真实顺序先固定纪律再运行 hook；审阅路径记录在 `packages/seep-lab/test/lab-rewrite.test.mjs`。下载内容仅作文本审阅，没有安装或执行。**真实 DSH 进程仍未启动验收**。

完整当前源码另行复制到临时 agent 后，**54 项技能、55 条路由、627 个技能文件、3 个 runtime 文件、3 个宿主入口**逐项核验通过，并记录归属凭据。删参考、改 runtime、删纪律三个负向试验均失败，恢复后重新通过；临时目录已清理。

来源和保留范围复查：**56 个旧入口摘要**、含它们在内的 **239 条唯一旧源摘要**、**338 条唯一交付摘要**及 **960 个新增领域本地链接**均核对通过。原版 248 个已跟踪技能文件中，仅总控 `softseep/SKILL.md` 因分流发生变动，237 个专业技能文件和 10 份原有总控参考未改动。架构审查前备份的 428 个源码文件目前均仍存在。

最新 doctor 总览为 **55 PRESENT，36 DISCOVERED，11 MANUAL_CHECK_REQUIRED，8 DEGRADED**；`verified_version_probes=false`。这是注册表的路径发现和人工条件状态，不排除已注册 MCP 或其他替代路线，也不代表工具工作流通过。云/AD/设备、真实项目 O/C/N、UI/包回滚和远程目标仍未端到端执行。

## 本机工具与 MCP 引导增量（7b010fe）

沿用 agent 根目录的 `tools.json` 和原扫描/查询执行器，只扩展平铺控制元数据与显式 `-AgentDir`。自然语言增加/更新目录后，按技能顺序查找适合的 CLI/headless 入口并回填依据；不能确认时保留未知或候选。普通开发可只读查库存，扫描、登记和范围仍由用户请求决定。

| 检查 | 结果 | 范围 |
|---|---|---|
| 本机工具库存 | 37/37 通过 | PowerShell 5.1 与 7.7 各 18 项行为，加 1 项格式；含全部原有 19 项。主代理按 `-k powershell_`、`-k pwsh_` 与 `ScriptFormatTests` 分组执行，避免整组命令时限 |
| 路由 | 69/69 通过 | 增加/添加/更新/清单及用户目录句式；引用中的词不触发，nmap 任务不被库存路由抢走 |
| Pi/DSH 与旧兼容 | 65 项 + 53 项旧断言通过 | 共用运行时、开关、参数保护和原工作流保持 |
| 部署/安装/卸载保护 | 32 + 8 + 25 项通过 | 新技能内容照常校验；用户 `tools.json`、自装技能、MCP 与设置的保留规则不变 |
| 配置与生成文件 | 通过 | AGENTS 双平台生成一致；catalog 与生成索引一致 |
| 官方 Pi 离线请求 | 68/68 通过 | 两种布局、OpenAI/Google、Lab 开/关及排队边界中，synthetic Seep 和用户 MCP 工具名、描述及完整 schema 均保留至最终 SDK 请求体 |

本轮没有改动 MCP 连接、注册、开关、provider、Lab 扩展或安装器实现；只调整相关提示词，并增加上述离线 schema 检查。synthetic 定义没有执行器，未连接真实 MCP 或调用真实模型，不能据此宣称模型已选择或执行用户 MCP。实际工具目录和真实库存未扫描、改写；用户工具的控制能力需按本地说明或实际帮助结果如实记录，Linux/macOS 尚未实跑。

## 只读审查后确认的五项修复（7b010fe 之后）

本轮仅处理用户确认的五项，不扩展领域或工具管理架构：

- 两个 Pi 安装入口先只读核验已有配置和将覆盖的目标；复用安装/runtime 归属记录，未修改的旧 Seep 文件或与当前源码完全一致的文件可更新。用户修改、未知同名内容或无效配置保持原位置，并停止更新。备份后再检查一次；不把“备份中有副本”等同于原位保留。
- PowerShell 的坏 MCP/settings JSON 分支不再重建空配置覆盖；Bash 合并失败停止后续安装。无凭据且不同当前源码的同名内容保守视为未知，须由用户处理后再更新。
- DSH 在纪律求值时记录模式与修订号，使用官方原生步骤的 `turn` 关联组装快照；总闸/手动状态切换后拒绝过期步骤，包含没有新用户消息的自动续步，避免已固定的旧 Lab 纪律被放行。快照随步骤、idle 和 dispose 清理；普通关闭状态的新步原样通过。
- 库存保存和 JSON 输出支持 100 层容器，读取时排除字符串后检查深度；超限或序列化警告均失败，原库存不写。保持版本 1 和现有字段。
- 库存 Add/扫描共用平台路径比较：Windows 忽略大小写，Unix 区分大小写，换入口清除旧控制证据。

| 检查 | 本轮结果 | 证明范围 |
|---|---|---|
| 库存 | 49/49 通过 | PowerShell 5.1、7.7 各 24 项，加 1 项编码；原 37 项保留，深层结构完整、超限原字节/mtime 不变、路径比较及同路径标注保留 |
| Pi/DSH 运行时 | 70 项 + 53 条旧断言通过 | 新增 nativeDriver 带消息/空消息续步，在组装后或下游 next 中关闭、重开状态的回归，修复前失败、修复后通过；旧步骤拒绝、状态/历史不回写、后续关闭消息原样通过 |
| 部署与安装前核验 | 36/36 通过 | 核验只读、新 profile 不创建、旧凭据允许正常更新、多种本地冲突和坏配置拒绝 |
| 两个实际安装器 | 12/12 通过，22 次合成场景 | 正常旧版本升级、备份失败、个人 SYSTEM 保留；本地冲突及无效配置拒绝时，整个临时 profile 的文件集合、字节、mtime、旧凭据均不变 |
| 卸载归属保护 | 25/25 通过 | 原保留、备份、Keep/DryRun/恢复规则保持 |
| 路由及源码结构 | 69/69 路由通过，结构/索引一致 | 54 项技能、55 条路由、627 个技能文件；没有新增领域，原有专业分析技能未改 |

安装器测试均在临时仓库/profile 内执行，未修改真实配置、扫描实际工具、联网或切换 MCP。Linux/macOS 与真实 DSH 仍未实跑；Windows 测试不代表 Unix 分支或真实模型工具调用已验收。旧标签保持不动，本轮不创建正式发布标签。
