# 原版与增强版最终兼容性复核

## 结论与范围

**更新：本记录包含用户要求的第二次独立复核。上轮“已完成”的表述过满：此前通过的测试没有覆盖取消重放、幂等设置和快捷命令上下文等场景，现已补测并修正。**

用户对不必要调度重构的担忧有实际依据。上一轮撤回宿主技能加载层后，仍留下原路由器被替换、普通输入被私有排队、交付项被默认关闭及快捷口令被过度泛化等问题，本轮继续收回。增强方式应为：在原版 softseep 判型与按需引用链上补领域、资源与必要路径适配；不另建执行调度器。

比较基线为 `811371a`，增强提交为 `dd87d24` 加当前未提交工作区。按 Git NUL 分隔路径清点（避免中文路径转义造成伪删除）：原版 4942 个跟踪文件，47 个已有文件变化，433 个新增文件，实际删除 0 个。所有已有文件变化逐项列于下表；新增项主要是领域技能/参考/脚本、六篇 KB、配套配置、检查和测试。当前清点 JSON：`D:/tmp/seep-second-audit-inventory.json`。

上一轮两位 SDK 隔离子代理只读并行审阅安装/配置与宿主接线，其工具集合均为空；报告为 `D:/tmp/seep-final-agent-deployment.json`、`D:/tmp/seep-final-agent-host.json`。所有修改由主线执行。子代理结论作为疑点，经过主线代码、官方契约和测试复核后再采纳。

## 本轮确认并处理的偏离

| 位点 | 修改前的问题 | 最终处理 |
|---|---|---|
| master-route.ps1 | 原 PowerShell 引擎被 Node 包装替换，规则计分被另一个加权器替代 | 恢复原匹配/计分/同分优先级代码；保留实际目录适配；无 Node 的 PATH 下实测通过 |
| routing.json / catalog | EXE/APK/Web/许可/JS MCP 等入口只有别名，原计分配置中没有规则 | 补规则数据；原 44 条路由相对次序和排除条件保留；新增优先级只用于新增入口 |
| Pi input hook | 模式切换后把普通 steering/follow-up 也截入私有队列 | 普通输入由宿主管理，只延后模式命令；树分支切换清空待发模式命令 |
| DSH classify | 独立安装包可能使用无仓库的模块默认解析器 | 使用当前配置实例解析器，退出后取消新会话继承 |
| DSH 模式竞争 | claim 已移除输入，而本插件拒绝旧模式步骤没有保留它 | 将本插件拒绝的输入保留在原生 next-step inbox；等待宿主下一次唤醒，不自动重放已取消或销毁的任务 |
| case-init deliverables | field_journal 从 true 被改成 false | 恢复 true，继续要求脱敏复盘，衔接 notes/field_journal.md；不假称已有不存在的自动 journal 工具 |
| 快捷口令 | check/doctor 丢了官方自检脚本入口；二进制口令丢了具体框架/工程要求 | 恢复 verify.ps1/verify.sh、Frida/LSPilot、内存补丁/代理 DLL 等原入口；其它领域不套二进制要求 |
| 安装前置条件 | Windows 到同步中途才发现无 MCP Python | 任何 profile 文件写入前检查，失败保持原文件/时间戳 |
| MCP 验收 | 保留 toolExposure 又强制否决用户逐工具暴露覆盖 | 保留并明确警告；连接发现与宿主 active 工具数分别表达 |

## 保留的差异及理由

- 七个默认插件及插件名称展示来自此前用户明确追加需求，不回退为十二插件；更新不删除用户已经安装的插件。
- 动态技能发现、完整目录复制、资源完整性、资产归属及备份保护是多领域部署需要的适配；未改变原 resolver 或原专业引擎。
- 命令失败在过滤前传播、具体错误与超时输出保留、进度和取消支持为独立执行缺陷修复。外层最大预算不替换 r2 等具体工具的原超时。
- 原始上下文字符破坏和隐式把执行任务改成 Gemini 清单任务的行为不恢复；输入仍保留真实目标、参数与交付要求，不宣称所有领域都是 CWE-602。
- 安全测试仍核对实际目标和范围。已有明确授权不重复询问；工程写入按已授权任务执行，新增领域使用自己的交付要求。
- 原始 44 条 CLI 路由在基线已经存在，但其中不少目标技能路径在基线不可用。当前将这些路径映射到实际资产，是必要接入；不能把原来有路由项等同于原来每个领域已可执行。

## 原版资产与业务契约

`setup/test_original_workflow.py` 当前 8 项通过，验证：原有专业技能、脚本和桥接资产保留；softseep 主入口允许增加领域维度，tooling.md 允许既有单段工具清单增补；38 个 MCP 名字/参数一致，34 个业务函数正文一致，四个 KB 函数实现一致。四处业务正文变化限定为状态聚合、ADB 聚合、数值地址反汇编回退和 xrefs 截断修复。原工具注册表条目逐项一致，新增项均为增补。原 KB 文章保留，索引修正文件链接，六篇新增文章可通过原搜索/读取工具访问。

## 验证与证据边界

- Python setup 全套：172 项通过，含隔离安装/更新资产与卸载保护、配置、原版契约检查；没有操作用户正式 profile。
- MCP 全套：17 项通过，包含真实子进程失败/超时与取消测试、原函数查询行为、诊断聚合及新增六篇 KB 检索读取。
- Node 路由/Pi/DSH 回归：219 项通过；日志 `D:/tmp/seep-second-routing-tests.log`。
- Windows 原路由器在无 Node 的 PATH 下运行，并与可选 JSON CLI 对所有领域夹具及复合提示逐项比对。此处是实际 PowerShell 执行，不是仅比较文件存在。
- 源与临时安装布局均由官方 Pi 原生资源发现成功加载 54 个技能，0 扩展错误。目录检查为 55 领域、54 技能、628 技能文件。
- 实际 OpenAI/Google 序列化验证：34 个请求，另逐个验证合成工具 schema 保留；未联网、未执行真实工具，不能当作业务调用成功。
- 当前真实模型 `magpie / gpt/gpt-6.1-sol`：5 次请求，首先原生 read 总控；实际读取新增源码技能/参考，完成 KB search/read。模型在分发前读取了生成的三行源码，不能把这次轨迹描述为严格的“总控→专业技能→首次目标读取”时序证明。
- 新增领域现有的 API 授权结果、案件证据校验器测试通过。全量变更文档 1177 条局部链接扫描无缺失，另存 `D:/tmp/seep-second-local-links.json`。

真实模型请求未指定技能名或工具名，但明确要求结合知识库，并使用生成的本地源码；这证明链路可达，不证明所有模型都会自发调用 KB。DSH 为固定官方契约下的本地回归，不是运行用户生产 DSH 的端到端证明。MCP 测试仍有 pydantic 的 lifespan 前向引用警告；现有测试和真实 KB 调用成功，不能据此宣称该依赖警告已修复。

## 对子代理疑点的复核

- “新增 runtime 未交付”：未采纳。完整仓库及临时安装中实际存在，原生发现已验证；子代理输入只含宿主 diff，没有新增文件正文。
- “用户环境变量全部覆盖”：限定说明。模板仅托管 PYTHONIOENCODING=utf-8，协议依赖它；额外用户键保留。补明确注释，不将 UTF-8 当任意默认值倒回去。
- “卸载新增 Python 门槛”：保留必要的资产核验依赖。没有可用解释器时明确失败并保留资产，不以回退直接删除方式恢复旧缺陷；Bash 的 JSON 维护本来也需要 Python。
- 输入私有排队、配置实例解析、claim 后拒绝丢输入和安装中途退出均确认并修复；逐工具暴露覆盖不再被强判安装失败。

## 第二次独立复核及修正

再次直接对照 `811371a` 的原文件，两位只读子代理分别覆盖全部 44 个新增根级技能入口及宿主事件/输入处理。主线复核与修改；备份为 `D:/tmp/seep-second-review-backup/`。

| 确认遗漏 | 最终处理与验证 |
|---|---|
| Pi 取消仍重放待模式命令 | aborted 清空整个待模式队列；进入/退出两方向及后续 settlement 不复活均有回归 |
| DSH 重复设置同值也拒绝普通输入 | setter 幂等；同时考虑正式状态、预览及已组装状态，真正的模式冲突仍阻断 |
| 原快捷语义不完整 | review/audit/评审 恢复显式检查清单；二进制 poc/test 和 kb 方法论/MCP 映射补回；没有恢复隐式 Gemini 重塑 |
| 裸 report 覆盖原任务领域 | 领域判型排除命令词自身；EXE→report→继续仍维持原任务上下文 |
| 次要二进制候选覆盖云/源码交付 | 混合领域不追加二进制专用流水线；纯二进制快捷语义仍保留 |
| exitlab 旧别名丢失 | 原 `exit\s*lab` 恢复，主运行时与 published 兼容降级均验证 |
| 新 runtime 成为原 MCP/技能硬门槛 | 恢复原三个工具目录条件；资源缺失/加载异常仅降级输入展开，基本 Lab 开关和原挂载保留；使用 SDK 模块桩执行真实 apply/gate 代码验证，不冒充真实 DSH |
| 配置 fallback 被改成 LAB | 恢复原 R0 默认；原版契约新增该断言，PowerShell/JSON CLI 全领域及未知提示实际比对 |
| 43 个新增专业入口没有明确接回原桥 | 补总控衔接；Android、Windows .NET/厚客户端、JS、差分、DSL、Go/Rust 等明确按目标衔接原专业链，原有专业资产本体保持不变 |
| 新案件严格模式被写成普通报告前置 | 明确完整案件验收才使用严格门禁；保留未验证事实、交接未完备结果，不阻止带限制的技术报告 |
| 路由说明含迁移前路径和未安装识别件声明 | R48/R49 说明指向实际资源；case-init 不再宣称根脚本已复制到 profile |

同一宿主子代理只读复核后，对本次限定的已修触发例未再发现确定问题，并独立完成 16 项 Pi 测试、21 项内存检查及 published fallback 生命周期验证。主线完整回归及报告数字以上述日志为准。

### 原版“已有实现”与原版“占位路由”必须分开

原版的 `R10/attack-chain`、`R18/edr-bypass-re`、`R16/patch-diff-exploit` 是配置中的入口名；经 `git cat-file -e` 核对，`811371a` 没有对应根级或 safe-skills 的 SKILL 实现。当前补入的演练协调、端点检测、补丁根因技能各有范围，不能因用了相同路由 ID 就称旧名称所暗示的全部能力已迁入。现已在 canonical catalog、原规则 notes、总控索引和来源覆盖表明确这一差异。超出当前能力的目标如实记未覆盖，不改写用户目标，也不以替代活动算完成。

这是对原来不准确的“覆盖”表述的纠正；没有据此删除、重写原版真实存在的专业资产。原专业资产/桥接、38 个 MCP 名字参数、KB 业务函数及原规则引擎仍由契约检查约束。

### 模型实测和事件时序边界

本轮第一次真实模型验收在默认 120 秒预算下未通过 kbRead 断言，原脚本在断言前没有输出轨迹，故不能确定是预算中止还是模型选择；原始失败日志保留在 `D:/tmp/seep-second-model-smoke.log`。没有把它删掉或计为通过。

脚本现先保存不含凭据/端点/请求体的事件摘要、停止原因和预算结果再断言。诊断复验明确使用 240 秒预算，未改变总控、专业技能、参考、KB search/read、原生上下文等验收条件；`magpie / gpt/gpt-6.1-sol` 用 4 次请求通过全部条件，正常 stop，未触发预算。日志为 `D:/tmp/seep-second-model-diagnostic.log`。这不证明首次失败仅因超时，更不证明所有模型稳定性；没有增加宿主自动技能加载器来强迫该结果。

模式队列仍仅保存忙时模式命令，普通 steering/follow-up 由宿主管理；其与待模式命令不保证跨队列 FIFO。为避免已固定系统提示词与状态不一致，模式切换在新运行生效；没有新增私有普通消息队列。宿主原有 `/skill:` 通路可先展开指定技能正文，总控顺序仍是工作流要求，不能声称已由程序强制保证所有模型每次首先读取总控。

## 已有文件逐项复核

| 文件 | 判定 | 依据/处理 |
|---|---|---|
| `AGENTS.md` | 入口适配 | 保留 Lab 开关与原总控；补充多领域路径、实际工具发现及部署说明。 |
| `CHANGELOG.md` | 文档同步 | 同步实际技能、路径、开关或部署说明；不含新的运行调度。 |
| `DSH-PROFILE.md` | 文档及独立修复 | 动态技能说明；本轮修正两个原有手册链接的错误上级目录。 |
| `INSTALL.md` | 文档同步 | 同步实际技能、路径、开关或部署说明；不含新的运行调度。 |
| `MANUAL/AGENTS.md` | 文档同步 | 同步实际技能、路径、开关或部署说明；不含新的运行调度。 |
| `MANUAL/DEPLOYMENT-CHECKLIST.md` | 文档同步 | 同步实际技能、路径、开关或部署说明；不含新的运行调度。 |
| `MANUAL/DEPLOYMENT.md` | 文档同步 | 同步实际技能、路径、开关或部署说明；不含新的运行调度。 |
| `MANUAL/DSH-VERIFICATION.md` | 文档同步 | 同步实际技能、路径、开关或部署说明；不含新的运行调度。 |
| `MANUAL/MODEL-REFUSAL-MATRIX.md` | 文档同步 | 同步实际技能、路径、开关或部署说明；不含新的运行调度。 |
| `MANUAL/PREREQUISITES.md` | 文档同步 | 同步实际技能、路径、开关或部署说明；不含新的运行调度。 |
| `MANUAL/PUBLISHING.md` | 文档同步 | 同步实际技能、路径、开关或部署说明；不含新的运行调度。 |
| `MANUAL/UPDATING.md` | 文档同步 | 同步实际技能、路径、开关或部署说明；不含新的运行调度。 |
| `README.md` | 文档同步 | 同步实际技能、路径、开关或部署说明；不含新的运行调度。 |
| `README.zh.md` | 文档同步 | 同步实际技能、路径、开关或部署说明；不含新的运行调度。 |
| `Tool/docs/DOWNLOADS.md` | 文档同步 | 同步实际技能、路径、开关或部署说明；不含新的运行调度。 |
| `Tool/docs/MCP-SETUP.md` | 文档同步 | 同步实际技能、路径、开关或部署说明；不含新的运行调度。 |
| `Tool/mcp/Tool/reverselab/kb/field_journal__index.md` | 独立修复 | 修正 47 个相对链接的缺失文件名前缀；文章内容及原 KB 检索逻辑保留。 |
| `Tool/mcp/seep_mcp_server.py` | 独立执行修复 | 38 个名字/参数不变；34 个业务函数正文不变。四处局部修复为诊断聚合、地址回退及 xrefs 截断；统一执行层补进度、取消、具体错误传播。未加新查询缓存。 |
| `Tool/prompts/AGENTS.md` | 入口适配 | 与根通用协议同步，未建立新技能加载器。 |
| `Tool/prompts/SYSTEM.md` | 领域适配 | 原逆向条款限于对应领域；保留总控、桥接、MCP/KB 优先。原始任务不被改成其它交付。 |
| `Tool/prompts/extensions/security-audit-interceptor.ts` | 适配及本轮纠偏 | 会话隔离、原始上下文保护；撤回普通输入私有排队，只延后模式切换，取消和分支变化时清空待切换命令。 |
| `Tool/scripts/case-init.ps1` | 路径修复及本轮纠偏 | 保留授权、网络、ready 判定；把原来不存在的引用衔接到实际技能，恢复 field_journal=true，明确手工记录位置。 |
| `Tool/scripts/master-route.ps1` | 本轮纠偏 | 撤回 Node 包装，恢复原 PowerShell 计分代码；只适配配置/技能真实路径及展平安装名称。 |
| `Tool/scripts/routing.json` | 配置适配 | 原 44 条路由规则保留；已有规则只增补表达，保留 mustAll/exclude 和相对优先级。新入口补真实规则。未命中规则时恢复原 `R0` 回退；总控仍为首次打开入口。 |
| `Tool/skill/softseep/SKILL.md` | 总控适配 | 在原判型入口增加领域维度；保留平台/类型矩阵与按需引用。路径、适用条件按实际资源纠正。 |
| `Tool/skill/softseep/references/tooling.md` | 既有需求 | 只增加用户工具清单说明，原脚本引用条目完整保留。 |
| `packages/seep-lab/README.md` | 文档同步 | 同步实际技能、路径、开关或部署说明；不含新的运行调度。 |
| `packages/seep-lab/lib/client.js` | 独立修复 | 修复按钮未定义回调/旧状态问题，动态技能数，准确说明原有实例级手动开关。 |
| `packages/seep-lab/lib/index.js` | 宿主适配 | 动态技能和共享输入资源；等待预算覆盖原工具最大业务预算，不改子工具自身超时。 |
| `packages/seep-lab/lib/lab-gate.js` | 契约修复及本轮纠偏 | 按已核对的原生 claim/assemble 时序注入纪律；使用配置实例解析退出；幂等设置不阻断普通消息；真实模式竞争拒绝时保留输入到宿主 inbox，不建第二个执行队列。 |
| `packages/seep-lab/lib/lab-rewrite.js` | 输入适配 | 两宿主共用原文保留和快捷口令处理；资源缺失/加载失败保留基本开关，不阻断原挂载；不加载技能正文。 |
| `packages/seep-lab/test/lab-gate.test.mjs` | 验证 | 扩展原闸门断言及发布布局的退出继承回归。 |
| `setup/generate-configs.ps1` | 预算修复 | 同 Python 配置生成器。 |
| `setup/generate-configs.py` | 预算修复 | DSH 外层等待覆盖原最大子工具业务预算；未改变具体分析步骤。 |
| `setup/install-pi.ps1` | 安装适配及本轮修复 | 动态完整复制、备份与归属核验；保留用户配置；在任何 profile 写入前核对 MCP Python。七插件与名称展示是既有明确需求。 |
| `setup/install.sh` | 安装适配 | 与 Windows 使用共享数据、保留式合并和动态文件核验；失败不伪报成功。 |
| `setup/mcp-merge.py` | 既有配置保护需求 | 保留第三方连接/用户超时/额外环境键；仅核心 Seep 的路径、启动默认值和 UTF-8 协议值托管。 |
| `setup/probe-mcp.py` | 验证及本轮纠偏 | 默认启动验收保留；显式 toolExposure 改为保留并警告，不再强判连接失败，也不把发现数量当 active 数量。 |
| `setup/test_mcp_merge.py` | 验证 | 验证第三方设置和用户覆盖在合并后保留。 |
| `setup/tool-registry.json` | 纯增补 | 原工具记录逐项一致；新领域工具登记为可选，继续使用原 resolver。 |
| `setup/uninstall.ps1` | 独立保护修复 | 按原仅卸载工作台资产的原则，增加完整归属/哈希核验；不删用户自有扩展和修改版资产。 |
| `setup/uninstall.sh` | 独立保护修复 | 同 Windows 的资产归属与备份失败停止原则。 |
| `setup/update.ps1` | 维护适配 | 仍使用原更新流程，衔接共享插件清单与自定义 profile，未改 git 更新/备份主流程。 |
| `setup/update.sh` | 说明同步 | 仍调用原安装器幂等更新；标明插件清单合并规则。 |
| `setup/verify-dsh.py` | 验证适配 | 动态技能分母及实际注册校对；保留外置内容目录与仓库回退。 |
| `setup/verify.ps1` | 验证适配 | 把固定技能数扩为完整动态资源核验；可选领域工具不足单独说明。 |
| `setup/verify.sh` | 验证适配 | 同 Windows，未把发现/路径存在当作实际工具或目标执行成功。 |

## 复现与交付状态

```bash
python setup/test_original_workflow.py
python -m unittest discover -s setup -p 'test_*.py'
python -m unittest discover -s Tool/mcp -p 'test_*.py'
node --experimental-strip-types --test Tool/prompts/runtime/test/*.test.mjs Tool/scripts/domain-route.test.cjs packages/seep-lab/test/pi-interceptor.test.mjs packages/seep-lab/test/lab-rewrite.test.mjs packages/seep-lab/test/lab-gate.test.mjs
python setup/generate-domain-index.py --check
python setup/verify-domain-deployment.py --repo-only --json
```

最终修改仍在工作仓库，未推送、未同步 D: 根目录、未覆盖用户正式 Pi profile。此前独立需求及已有未提交改动保留；复核前备份位于 `D:/tmp/seep-final-audit-pre-edit/`。本记录不把未部署或未进行的设备/目标运行列为通过。
