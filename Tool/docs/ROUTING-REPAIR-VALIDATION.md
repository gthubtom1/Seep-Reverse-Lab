# 原版流程适配与新增能力验收

> 上一轮验收记录；最终收尾和补充发现以 [最终兼容性复核](FINAL-ORIGINAL-COMPATIBILITY-REVIEW.md) 为准。

本记录取代此前关于宿主自动加载技能的验收结论。该额外设计已撤回，不属于当前交付。

## 当前实现

沿用原版执行链：

```text
用户任务
  → softseep 总控
  → 判型与原有专业路线
  → 按需读取技能、参考、脚本
  → 原有知识库 search/read 与 MCP
  → 验证与交付
```

新增领域通过 `softseep/references/domain-routing.md` 的实际技能入口引用，知识库沿用原工具读取原目录及新增文章。宿主技能发现仍展示全部实际技能，不把新增能力降格成另一个分发层的候选。

- 已撤回 `skill-loader.cjs`、宿主技能正文注入、最多两个技能的选择规则，以及对应 Pi/DSH 改造。
- r2 函数查询保持原签名、每次重新分析；已撤回缓存、快查模式和新参数。
- 知识库 search/read 保持此前实现及参数，没有引入新的分类/模糊匹配规则。
- 逆向平台/类型矩阵、Windows SOP、windows-deep 桥接、门禁交叉映射继续从原入口引用。
- AGENTS、SYSTEM、softseep 描述和新增领域索引统一要求先总控，再按需引用；技能内路径与工作台根路径分别解析。

仅保留单独验证的缺陷修复：外部命令失败在过滤前传播；MCP 保留具体异常；超时保留部分输出；截断 xrefs 不崩溃；上下文不替换正常英文字母。诊断工具遇到可选 Java/r2/ADB 探测失败时记录组件错误并继续返回其他工具清单，目标分析错误仍然失败。

## 验证证据

- 路由与 Pi/DSH 原有 hook 回归：198 项通过，包括原上下文不变、无额外技能分发层的检查。
- MCP 失败、生命周期与原行为兼容回归：17 项通过。函数查询原签名和逐次执行、可选诊断失败不阻断其他组件、原始地址反汇编回退均有测试。
- 原版资源/入口兼容检查：5 项通过；`setup/test_original_workflow.py` 比较 `811371a` 中原有技能文件，保留原专业资产与桥接。softseep 主入口允许增加领域入口；tooling.md 既有工具清单说明为增补，其原引用条目保持。
- 部署资产回归：36 项通过；原生资源发现的源码与临时安装两种布局均发现 54 技能、0 扩展错误。
- 索引生成与路由目录检查通过，55 个领域指向 54 个实际技能。

真实模型使用隔离会话、生成的本地源码测试文件。用户要求结合知识库审查，但未指定技能、工具名或调用步骤；模型实际成功执行：

1. 原生 read：`softseep/SKILL.md`。
2. 原生 read：`softseep/references/domain-routing.md`。
3. 原生 read：新增 `source-code-audit/SKILL.md`。
4. 原生 read：生成的本地源码。
5. 实际 MCP：`seep_kb_search`。
6. 原生 read：新增领域的授权策略参考。
7. 实际 MCP：`seep_kb_read`，文章 `ctf-website/techniques/02-auth/jwt/00-overview.md`。

本次 `magpie / gpt/gpt-6.1-sol` 共 4 次模型请求；没有宿主自动注入专业正文，模型沿原版读取和调用机制完成链路。此前未明确要求结合知识库的试跑读到了总控、新技能和参考，但没有主动调用 KB；不能据此断言 KB 不可用，也不承诺每次任务都必然主动检索。

## 复现

```bash
python setup/test_original_workflow.py
python -m unittest discover -s Tool/mcp -p 'test_*.py'
python setup/test_domain_deployment.py
python setup/generate-domain-index.py --check
node Tool/scripts/domain-route.cjs --check
node packages/seep-lab/test/pi-resource-smoke.mjs <Pi SDK 根目录>
node packages/seep-lab/test/pi-model-routing-smoke.mjs <Pi SDK 根目录> <mcp.json> --live-model
```

日志在 `D:/tmp/seep-native-workflow-*.log` 与 `D:/tmp/seep-original-workflow-contract-tests.log`。已撤回设计的备份在 `D:/tmp/seep-withdrawn-dispatch-design/`。

## 边界

本轮修改在工作仓库完成；未推送、未同步 D: 根部署、未安装用户 Pi profile。临时安装验证不等于正式部署。真实模型证据限于一次本地源码任务，DSH 证据限于现有 hook 回归，不宣称所有领域/模型/设备已完整实测。原版 KB 文章保留检查与真实 search/read 成功，新增六篇文章均通过原工具搜索和全文读取；这不等于逐篇审核了全部知识库内容。
