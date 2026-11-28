---
name: database-config-review
title: "数据库权限、配置与安全回归"
description: "PostgreSQL/MySQL/MSSQL/MongoDB/Redis、TLS、角色、危险功能、审计与备份控制。支持具体执行、证据验证和修复复测，工具先探测，缺失如实降级。"
---

# 数据库权限、配置与安全回归

## 与原总控衔接

先由 `softseep` 判型；已完成判型的子任务沿用现有范围，不重复询问。若命中原 Windows、Android、许可或 JS 专业链，先沿用该链的桥接、质量门、工具优先级与回退；本入口补充专业方法，不替代原交付和验证流程。文中 CLI 是可用路线示例，实际执行仍优先使用适用且已暴露的 MCP。

## 触发与输入

用于：PostgreSQL/MySQL/MSSQL/MongoDB/Redis、TLS、角色、危险功能、审计与备份控制。

输入：实例/版本/云服务形态、配置与 grants 导出、脱敏角色图、测试账号/合成表、审计与备份策略。已有授权与范围沿用会话记录；不把旧版先例或参考文档当成新授权。缺输入时先完成独立可做部分，明确依赖该输入的步骤。

## 工具探测与降级

本域候选工具：`python, psql, mysql, sqlcmd, mongosh, redis-cli`。以下仅定位 PATH，不运行工具或连接目标：

```bash
python -c "import shutil,json; print(json.dumps({n:shutil.which(n) for n in ['python', 'psql', 'mysql', 'sqlcmd', 'mongosh', 'redis-cli']}, ensure_ascii=False))"
```

路径存在记 `DISCOVERED`，再按具体任务核版本、插件/规则/缓存、权限和本地健康检查；实际所需能力可用才记 `READY`。未安装、未注册或数据不足记 `DEGRADED` 并说明受影响步骤，继续适用的本地/人工替代。MCP 只使用当前宿主实际 tools/list 的名称/schema，不能根据旧表编造接口；不自动安装、联网更新或改全局配置。

## 具体工作流

1. 按实例、监听地址、网络边界、TLS 和管理员入口建表，区分配置来源与当前生效值，客户端版本只用于解释协议。

2. 核认证方式、默认/遗留账号、应用与 DBA 分离；从角色继承和对象 grants 重建有效权限，PUBLIC 与默认 privileges 分列。

3. 以只读元数据查询或导出检查数据库/模式/表/列权限，核 RLS、search_path、SECURITY DEFINER、文件/扩展/危险过程能力。

4. 核 TLS 强制、证书验证、静态加密/密钥归属、审计访问控制和保留；只检查配置/元数据，不启用 xp_cmdshell 或 COPY PROGRAM。

5. 使用批准合成表和两个测试角色验证正常查询与越界拒绝，拒绝时核行数和无写入；只读事务不代替权限边界。

6. 核备份/快照、恢复账号与恢复演练的最小权限，记录最近恢复点及恢复后业务一致性和审计情况。

7. 提交 grants/配置修复与回退，在同实例版本复测合法访问、拒绝、审计和连接兼容性。

## 按需加载与执行示例

先按问题读取 [references/_index.md](references/_index.md)，只加载当前阶段需要的资料；实际命令、输入输出及检查方式见 [执行衔接](references/execution.md)。该页列出的脚本同样按需加载，不在路由阶段运行目标动作。

- [db-misconfig-checklist.md](references/db-misconfig-checklist.md)

## 下游专业入口

- [源码安全审计、修复与回归](../source-code-audit/SKILL.md)
- [云身份、Kubernetes 与容器安全验证](../cloud-k8s-security-review/SKILL.md)
- [API 契约、授权与业务安全测试](../api-security-review/SKILL.md)

## 交付与验收

交付：实例暴露与 TLS、有效权限、危险能力配置、审计/备份缺口和修复复测。每项绑定输入/目标版本、方法、工具状态、原始产物定位与 SHA-256（有文件时）、预期/实测和限制。状态分为 `confirmed / candidate / inconclusive / not_tested`；工具成功退出不能代替业务或领域验收。

修复后用相同边界、正常对照与原失败场景复测；输出实际通过数/所需场景数、遗留项、负责人和复验条件。报告与案件可按 [本地案件契约](../case-evidence-review/references/case-format.md) 交接，独立的小任务不强制初始化全局案件系统。

## 能力限制

客户端均外部可选；不默认猜密码、导出业务数据或执行 OS 命令，托管数据库限制需独立记录。

## 来源

迁移来源、旧源 SHA-256、改写方式、上游与许可状态见 [PROVENANCE.md](PROVENANCE.md)。本次迁移只执行本地轻量检查，未联网核验上游、运行扫描或旧样本；文档中的实施示例不是已执行结果。
