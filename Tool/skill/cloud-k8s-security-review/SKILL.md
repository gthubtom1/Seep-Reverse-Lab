---
name: cloud-k8s-security-review
title: "云身份、Kubernetes 与容器安全验证"
description: "IAM、RBAC、Pod/Secret、控制面审计、Kubelet 边界、容器配置与修复复测。支持具体执行、证据验证和修复复测，工具先探测，缺失如实降级。"
---

# 云身份、Kubernetes 与容器安全验证

## 与原总控衔接

先由 `softseep` 判型；已完成判型的子任务沿用现有范围，不重复询问。若命中原 Windows、Android、许可或 JS 专业链，先沿用该链的桥接、质量门、工具优先级与回退；本入口补充专业方法，不替代原交付和验证流程。文中 CLI 是可用路线示例，实际执行仍优先使用适用且已暴露的 MCP。

## 触发与输入

用于：IAM、RBAC、Pod/Secret、控制面审计、Kubelet 边界、容器配置与修复复测。

输入：账号/集群/namespace 范围、身份策略、脱敏 YAML/JSON、版本、准入配置、审计导出与变更计划。已有授权与范围沿用会话记录；不把旧版先例或参考文档当成新授权。缺输入时先完成独立可做部分，明确依赖该输入的步骤。

## 工具探测与降级

本域候选工具：`python, kubectl, aws, trivy`。以下仅定位 PATH，不运行工具或连接目标：

```bash
python -c "import shutil,json; print(json.dumps({n:shutil.which(n) for n in ['python', 'kubectl', 'aws', 'trivy']}, ensure_ascii=False))"
```

路径存在记 `DISCOVERED`，再按具体任务核版本、插件/规则/缓存、权限和本地健康检查；实际所需能力可用才记 `READY`。未安装、未注册或数据不足记 `DEGRADED` 并说明受影响步骤，继续适用的本地/人工替代。MCP 只使用当前宿主实际 tools/list 的名称/schema，不能根据旧表编造接口；不自动安装、联网更新或改全局配置。

## 具体工作流

1. 固定账号/region/cluster/namespace 与当前身份；离线优先用导出，不输出 Secret 正文，在线命令显式 context 与 namespace。

2. 重建主体/组→RoleBinding/ClusterRoleBinding→实际规则，区分命名空间与集群权限、聚合角色及外部授权器。

3. 复核 Pod 安全标准版本及 warn/audit/enforce，逐个看实际普通/init/ephemeral 容器的 UID、能力、seccomp、宿主挂载和节点隔离。

4. 沿 Secret 创建、挂载、读取、轮换、备份与退役核权限；Base64 不是静态加密，无需读取值就能完成大多数配置验证。

5. 对 IAM 分别审查身份/资源/组织策略和 aud/sub 信任条件；Access Analyzer 记录分析器类型、信任区、区域和支持资源分母。

6. 控制面 API 审计按 auditID/阶段/主体/资源/结果码关联，Kubelet 节点入口另核认证授权和观测，不把 Kubernetes Events 当 API 审计。

7. 在批准的测试 namespace/账号验证最小业务操作和预期拒绝，提交配置修复与回退；用同范围快照及实际准入/权限结果复验。

## 按需加载与执行示例

先按问题读取 [references/_index.md](references/_index.md)，只加载当前阶段需要的资料；实际命令、输入输出及检查方式见 [执行衔接](references/execution.md)。该页列出的脚本同样按需加载，不在路由阶段运行目标动作。

- [k8s-cloud-checklist.md](references/k8s-cloud-checklist.md)
- [seep-aws-iam-analyzer-review.md](references/seep-aws-iam-analyzer-review.md)
- [seep-k8s-audit-coverage.md](references/seep-k8s-audit-coverage.md)
- [seep-k8s-pod-and-secret-controls.md](references/seep-k8s-pod-and-secret-controls.md)
- [seep-k8s-rbac-effective-access.md](references/seep-k8s-rbac-effective-access.md)
- [seep-kubelet-node-boundary.md](references/seep-kubelet-node-boundary.md)

## 下游专业入口

- [软件供应链、SBOM 与构建信任验证](../supply-chain-security-review/SKILL.md)
- [SAML/OIDC/OAuth 联邦身份测试](../identity-federation-review/SKILL.md)
- [授权红队与紫队演练总控](../red-team-exercise-review/SKILL.md)

## 交付与验收

交付：有效权限表、工作负载/节点控制差异、密钥生命周期、审计覆盖、修复与验证证据。每项绑定输入/目标版本、方法、工具状态、原始产物定位与 SHA-256（有文件时）、预期/实测和限制。状态分为 `confirmed / candidate / inconclusive / not_tested`；工具成功退出不能代替业务或领域验收。

修复后用相同边界、正常对照与原失败场景复测；输出实际通过数/所需场景数、遗留项、负责人和复验条件。报告与案件可按 [本地案件契约](../case-evidence-review/references/case-format.md) 交接，独立的小任务不强制初始化全局案件系统。

## 能力限制

kubectl/aws/trivy 均外部可选；不默认读取全部 Secrets、探测元数据、执行容器逃逸或修改集群。

## 来源

迁移来源、旧源 SHA-256、改写方式、上游与许可状态见 [PROVENANCE.md](PROVENANCE.md)。本次迁移只执行本地轻量检查，未联网核验上游、运行扫描或旧样本；文档中的实施示例不是已执行结果。
