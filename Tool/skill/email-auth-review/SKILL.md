---
name: email-auth-review
title: "邮件认证、钓鱼分析与租户控制"
description: "EML/头分析、SPF/DKIM/DMARC 对齐、BEC/品牌仿冒、网关与租户邮件安全。支持具体执行、证据验证和修复复测，工具先探测，缺失如实降级。"
---

# 邮件认证、钓鱼分析与租户控制

## 与原总控衔接

先由 `softseep` 判型；已完成判型的子任务沿用现有范围，不重复询问。若命中原 Windows、Android、许可或 JS 专业链，先沿用该链的桥接、质量门、工具优先级与回退；本入口补充专业方法，不替代原交付和验证流程。文中 CLI 是可用路线示例，实际执行仍优先使用适用且已暴露的 MCP。

## 触发与输入

用于：EML/头分析、SPF/DKIM/DMARC 对齐、BEC/品牌仿冒、网关与租户邮件安全。

输入：原始 EML、可信收件网关边界、保存时 DNS/认证结果、转发链、租户策略与测试域/账号。已有授权与范围沿用会话记录；不把旧版先例或参考文档当成新授权。缺输入时先完成独立可做部分，明确依赖该输入的步骤。

## 工具探测与降级

本域候选工具：`python, dig, nslookup`。以下仅定位 PATH，不运行工具或连接目标：

```bash
python -c "import shutil,json; print(json.dumps({n:shutil.which(n) for n in ['python', 'dig', 'nslookup']}, ensure_ascii=False))"
```

路径存在记 `DISCOVERED`，再按具体任务核版本、插件/规则/缓存、权限和本地健康检查；实际所需能力可用才记 `READY`。未安装、未注册或数据不足记 `DEGRADED` 并说明受影响步骤，继续适用的本地/人工替代。MCP 只使用当前宿主实际 tools/list 的名称/schema，不能根据旧表编造接口；不自动安装、联网更新或改全局配置。

## 具体工作流

1. 原始 EML 只读保全哈希，记录取证时间与可信网关；不渲染远程图片、不点击 URL、不执行附件。

2. 从可信接收跳向上分析 Received 链，分开 RFC5322 From、envelope sender、Reply-To 和显示名；攻击者可伪造更早的头。

3. 核 SPF 的身份与 DKIM d=、selector、签名结果；DMARC 要求至少一种机制成功且与 From 对齐，SPF pass 本身不够。

4. 离线 DNS 导出核 SPF include/redirect 与查找预算、DKIM 轮换及 DMARC p/sp/adkim/aspf/rua；当前 DNS 不能倒推历史发送时结果。

5. 分析 MIME 结构、URL 主机/编码和附件哈希，保留品牌仿冒与 BEC 证据；仅在已授权情报范围查询外部来源。

6. 租户检查外部转发、委托、OAuth 同意、反钓鱼策略和 MFA，在自有测试域/信箱发普通测试邮件验证认证/转发变化。

7. 输出认证与内容判断、置信度、IOC 语境和修复措施，用新测试邮件及网关日志复测。

## 按需加载与执行示例

先按问题读取 [references/_index.md](references/_index.md)，只加载当前阶段需要的资料；实际命令、输入输出及检查方式见 [执行衔接](references/execution.md)。该页列出的脚本同样按需加载，不在路由阶段运行目标动作。

- [email-auth-checklist.md](references/email-auth-checklist.md)
- [hacktricks-detecting-phishing.md](references/hacktricks-detecting-phishing.md)

## 下游专业入口

- [威胁情报采集、核验与检测交接](../threat-intelligence-review/SKILL.md)
- [SAML/OIDC/OAuth 联邦身份测试](../identity-federation-review/SKILL.md)
- [证据驱动技术报告与文档编写](../evidence-report-writing/SKILL.md)

## 交付与验收

交付：头与认证矩阵、可信跳说明、仿冒/附件静态证据、租户修复与验证。每项绑定输入/目标版本、方法、工具状态、原始产物定位与 SHA-256（有文件时）、预期/实测和限制。状态分为 `confirmed / candidate / inconclusive / not_tested`；工具成功退出不能代替业务或领域验收。

修复后用相同边界、正常对照与原失败场景复测；输出实际通过数/所需场景数、遗留项、负责人和复验条件。报告与案件可按 [本地案件契约](../case-evidence-review/references/case-format.md) 交接，独立的小任务不强制初始化全局案件系统。

## 能力限制

离线解析器不验证 DKIM 密码学或 SPF DNS；Authentication-Results 只在可信网关边界内可信，不自动外投邮件或样本。

## 来源

迁移来源、旧源 SHA-256、改写方式、上游与许可状态见 [PROVENANCE.md](PROVENANCE.md)。本次迁移只执行本地轻量检查，未联网核验上游、运行扫描或旧样本；文档中的实施示例不是已执行结果。
