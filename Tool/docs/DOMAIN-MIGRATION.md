# 多领域融合与使用

本次以当前原版 `Seep-Reverse-Lab@811371a` 为运行底座，从旧二开 `SEEP-Workbench@2d84c02` 迁入领域方法与下游资料。保留原版 PE、APK、客户端许可、Web 和既有 MCP；不导入旧版的全局 Agent 协议，不把安装环境和外部工具存在视为既成事实。

## 按原版方式接入

沿用 `softseep → 专业技能 → references / scripts / MCP → 验证交付`。总控先选领域，逆向任务再判断平台与运行时。专业技能正文说明具体工作流，下游资料随技能完整安装，只有需要时才读取。

当前目录保留原有技能名和先前已建立的新入口名，避免显式调用失效。名称中的 `review` 不代表只能审阅已有报告，实际能力以技能正文、参考索引及可用工具为准。R46、R47 共用重建技能入口，但保留规格提取、实现和行为验收的不同阶段。

完整路由见 [领域入口对照](DOMAIN-ENTRIES.md)，旧二开每个技能目录的承接位置见 [源技能覆盖清单](SOURCE-COVERAGE.md)。源资料及改编记录见各新增技能的 `PROVENANCE.md`。该记录区分旧源文件哈希与迁入后文件；旧资料中的上游归属没有核实到的部分保留待核说明，不把融合视为重新授权。

## 领域选择

Pi 启动时只展示技能名称、描述和路径，命中后读取正文；DSH 使用现有技能目录发现。几十个领域不需要同时加载正文。跨领域任务保留多个候选，按输入与交付依赖组合。

```text
lab：分析这个 Kubernetes 配置的 RBAC，并给出修复后的复测方法
lab：用 Ghidra 分析本地样本的协议编码函数并导出依据
lab：为这次红队演练制定范围内的阶段计划和检测验证表
lab：根据自有项目的规格实现功能并验证行为一致性
```

在已开启 Lab 的 Pi 会话中，也可以显式用 `/skill:source-code-audit` 等命令选择领域。显式选择只完成领域选择，不隐式开启 Lab；之后由专业技能核对输入，不重复强制走客户端许可流程。

仓库内有可重复运行的路由入口：

```bash
node Tool/scripts/domain-route.cjs --hint "分析 Kubernetes RBAC" --json
node Tool/scripts/domain-route.cjs --check
```

Windows 的 `master-route.ps1 -Hint ... -OutDir ...` 保留旧调用形式，调用同一判型器，写出 `route-scope.md` 和 `route.json`。现有 `case-init.ps1` 可以继续解析其 PRIMARY 字段。`Tool/scripts/routing.json` 是兼容视图；唯一可编辑领域目录为 `Tool/prompts/runtime/domain-catalog.json`。

## 敏感词替换与领域前缀

两项机制均保留并扩展，不再把不同领域统一写成 CWE-602：

- Lab 关闭时不替换、不加领域前缀、不展开快捷口令。
- Lab 开启时，结合领域和任务上下文形成专业化表述、领域前缀和适用分类提示；原始目标、操作与交付要求保留供核对。
- 客户端上下文中的“绕过”可表达为“旁路验证”，云权限检查则采用身份、RBAC 和有效权限等术语。
- CWE 用于有证据的弱点根因，CWE-602 只用于符合其定义的情况。ATT&CK、配置基线、证据保全和规格验收分别服务不同任务。
- 路径、URL、代码和引号标识符受保护；框架注入内容、工具输出和斜杠命令不作为普通用户任务改写。
- 专业表述不虚构授权、不隐藏真实请求，也不把分析或实施请求缩减成只列清单。它减少表达歧义，不保证模型或服务接受请求。

Pi 和 DSH 共用 `Tool/prompts/runtime/task-normalizer.cjs` 与相邻领域目录。Pi 安装器把运行时完整复制到 `~/.pi/agent/runtime/`；DSH 接线包从配置仓库加载，无需复制第二套词表。`lab.rewrites`、`lab.lastRewrite` 等状态用于核对实际处理。文字进入/退出命令按会话隔离；DSH 面板手动按钮保留原版实例开关语义，会影响该实例已有及后续会话。

旧 `gemini-safe.flag` 会将部分操作请求变成清单请求，与保留任务意图的要求不同，本次不恢复这种语义变化。原有 provider 配置属于既有独立机制，领域融合不以修改过滤设置作为验收标准。

## 工具与实际可用性

`local-tools` 保留旧库的本机工具库存能力，可以在普通对话中通过原生技能发现使用，无需先开启 Lab。查询只核对已登记路径；指定目录扫描、登记和失效标记使用其随附脚本。用户的 `tools.json` 保存在选定的本机 profile，不随仓库分发，也不自动转换成注册表固定工具。

领域工具接入原版 `setup/tool-registry.json` 与 `Tool/mcp/tool_resolver.py` 的路径解析机制。新增外部工具均为可选，不会因缺少某个领域工具而阻止核心工作台启动，也不会自动下载或安装它们。

```bash
# 查看内容、参考文件数量、工具发现结果和需人工确认的设备/许可条件
python Tool/scripts/domain-doctor.py --domain R26
python Tool/scripts/domain-doctor.py --domain ghidra-export-review --json

# 只运行所选工具的本地版本/帮助探测，不对目标发起扫描
python Tool/scripts/domain-doctor.py --domain source-code-audit --verify
```

`PRESENT` 只证明技能正文存在，`DISCOVERED` 只证明发现工具路径，`VERIFIED` 只证明本地版本探测通过。设备访问、远程权限、商业许可和领域端到端效果需在实际项目中验证。Ghidra、Binary Ninja、iOS、硬件和 SDR 路线会列出各自附加条件。

## 安装与验收

本次实际检查范围、结果及未验证项见 [融合验证记录](DOMAIN-VALIDATION.md)；后续跨层审查与复刻适配说明见 [系统关联审查](ARCHITECTURE-ADAPTATION-AUDIT.md)。

沿用原安装入口，不另造全局部署机制。Pi 安装动态遍历技能目录，连同参考与脚本完整复制；`safe-skills` 继续展平。DSH 指向仓库技能根。

```bash
python setup/verify-domain-deployment.py --help
python setup/generate-domain-index.py --check
node Tool/scripts/domain-route.cjs --check
```

Pi 的完整部署检查逐项比较源技能文件、共享运行时，以及扩展、Lab 纪律和 AGENTS 三个宿主入口，不能用“仓库技能数量”代替“实际已安装”。成功安装后记录本次实际部署的资产凭据，卸载时据此识别归属；未知归属、额外文件或本地修改的资产保留并报告。DSH 仍应启动宿主后核对真实注册表。代码测试或沙箱复制通过不会被写成真实 Pi/DSH 宿主验收通过。

如果 DSH 的 `contentRoot` 含外置 `skill/` 或 `safe-skills/`，插件沿用原版选择规则，从外置内容加载技能；必须同步新领域内容到该位置，或者使用仓库默认内容。外置 `kb/` 同样需要自行同步相应知识库资料。只有外置知识库或案例时，技能仍回退到仓库。

## 维护

修改 `domain-catalog.json` 后运行：

```bash
python setup/generate-domain-index.py
```

生成路由文档和兼容 JSON，再运行对应检查。迁移新的外部资料时记录来源、版本与改编文件，核对下游链接；新工具加入工具注册表，避免写死个人电脑路径。
