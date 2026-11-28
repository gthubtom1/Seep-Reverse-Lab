---
name: windows-ad-security-review
title: "Windows 与 AD 身份配置和检测验证"
description: "AD 管理路径、ACL/委派/AD CS 配置、Kerberos 遥测、GPO、生效基线与试点复测。支持具体执行、证据验证和修复复测，工具先探测，缺失如实降级。"
---

# Windows 与 AD 身份配置和检测验证

## 与原总控衔接

先由 `softseep` 判型；已完成判型的子任务沿用现有范围，不重复询问。若命中原 Windows、Android、许可或 JS 专业链，先沿用该链的桥接、质量门、工具优先级与回退；本入口补充专业方法，不替代原交付和验证流程。文中 CLI 是可用路线示例，实际执行仍优先使用适用且已暴露的 MCP。

## 触发与输入

用于：AD 管理路径、ACL/委派/AD CS 配置、Kerberos 遥测、GPO、生效基线与试点复测。

输入：域/OU/DC/成员机范围、脱敏组/ACL/GPO/证书模板导出、事件 XML、测试账号和受支持设备。已有授权与范围沿用会话记录；不把旧版先例或参考文档当成新授权。缺输入时先完成独立可做部分，明确依赖该输入的步骤。

## 工具探测与降级

本域候选工具：`python, powershell, pwsh`。以下仅定位 PATH，不运行工具或连接目标：

```bash
python -c "import shutil,json; print(json.dumps({n:shutil.which(n) for n in ['python', 'powershell', 'pwsh']}, ensure_ascii=False))"
```

路径存在记 `DISCOVERED`，再按具体任务核版本、插件/规则/缓存、权限和本地健康检查；实际所需能力可用才记 `READY`。未安装、未注册或数据不足记 `DEGRADED` 并说明受影响步骤，继续适用的本地/人工替代。MCP 只使用当前宿主实际 tools/list 的名称/schema，不能根据旧表编造接口；不自动安装、联网更新或改全局配置。

## 具体工作流

1. 将人类管理员、服务身份、计算机和恢复账号分开，锁定 DC/成员机版本、补丁与域功能级别，建立允许登录路径。

2. 从组成员、ACL、委派和 AD CS 模板配置构建主体到高权限资产的候选路径，标边的来源/时间与缺失条件；不执行凭据提取来填图。

3. 对照 GPO 链接与 gpresult/RSOP 实际生效结果，检查管理工作站隔离、NTLM/SMB 签名要求及证书模板用途/批准/主体范围。

4. 按 4728/4732/4756 等组范围关联变更，5136 核 SACL 与操作关联 ID，保留 SID/GUID；显示名不作为主键。

5. 4769 先按 Event.Version 和 DC 解析差异归组，区分票据请求与实际服务访问；无事件先核审计/采集覆盖。

6. 在批准隔离环境以普通测试账号验证合法登录、预期拒绝和 Protected Users 兼容性，记录客户端与 DC 两端结果及应急回退。

7. 将候选路径转为最小权限/GPO/模板修复任务，用配置快照和正常业务回归复测；恢复演练单独验收。

## 按需加载与执行示例

先按问题读取 [references/_index.md](references/_index.md)，只加载当前阶段需要的资料；实际命令、输入输出及检查方式见 [执行衔接](references/execution.md)。该页列出的脚本同样按需加载，不在路由阶段运行目标动作。

- [defensive-ad-control-baseline.md](references/defensive-ad-control-baseline.md)
- [defensive-directory-change-evidence.md](references/defensive-directory-change-evidence.md)
- [defensive-kerberos-ticket-telemetry.md](references/defensive-kerberos-ticket-telemetry.md)
- [defensive-protected-users-rollout.md](references/defensive-protected-users-rollout.md)

## 下游专业入口

- [SAML/OIDC/OAuth 联邦身份测试](../identity-federation-review/SKILL.md)
- [端点观测、检测覆盖与良性仿真](../endpoint-detection-review/SKILL.md)
- [授权红队与紫队演练总控](../red-team-exercise-review/SKILL.md)

## 交付与验收

交付：管理与授权路径图、配置/生效差异、目录与票据证据、兼容性试点和修复复测。每项绑定输入/目标版本、方法、工具状态、原始产物定位与 SHA-256（有文件时）、预期/实测和限制。状态分为 `confirmed / candidate / inconclusive / not_tested`；工具成功退出不能代替业务或领域验收。

修复后用相同边界、正常对照与原失败场景复测；输出实际通过数/所需场景数、遗留项、负责人和复验条件。报告与案件可按 [本地案件契约](../case-evidence-review/references/case-format.md) 交接，独立的小任务不强制初始化全局案件系统。

## 能力限制

不迁入 DCSync、票据伪造、强制认证/中继或凭据窃取完整链；配置路径是风险候选，不能称已获得域权限。

## 来源

迁移来源、旧源 SHA-256、改写方式、上游与许可状态见 [PROVENANCE.md](PROVENANCE.md)。本次迁移只执行本地轻量检查，未联网核验上游、运行扫描或旧样本；文档中的实施示例不是已执行结果。
