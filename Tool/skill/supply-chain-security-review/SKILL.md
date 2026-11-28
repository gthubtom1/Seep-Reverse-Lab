---
name: supply-chain-security-review
title: "软件供应链、SBOM 与构建信任验证"
description: "依赖风险、SBOM/SCA、CI/CD、制品签名、OIDC 构建身份与修复验证。支持具体执行、证据验证和修复复测，工具先探测，缺失如实降级。"
---

# 软件供应链、SBOM 与构建信任验证

## 与原总控衔接

先由 `softseep` 判型；已完成判型的子任务沿用现有范围，不重复询问。若命中原 Windows、Android、许可或 JS 专业链，先沿用该链的桥接、质量门、工具优先级与回退；本入口补充专业方法，不替代原交付和验证流程。文中 CLI 是可用路线示例，实际执行仍优先使用适用且已暴露的 MCP。

## 触发与输入

用于：依赖风险、SBOM/SCA、CI/CD、制品签名、OIDC 构建身份与修复验证。

输入：锁文件、SBOM、制品及摘要、CI 配置、签名/bundle/受信根、离线漏洞库时间、构建身份策略。已有授权与范围沿用会话记录；不把旧版先例或参考文档当成新授权。缺输入时先完成独立可做部分，明确依赖该输入的步骤。

## 工具探测与降级

本域候选工具：`python, syft, trivy, cosign, osv-scanner`。以下仅定位 PATH，不运行工具或连接目标：

```bash
python -c "import shutil,json; print(json.dumps({n:shutil.which(n) for n in ['python', 'syft', 'trivy', 'cosign', 'osv-scanner']}, ensure_ascii=False))"
```

路径存在记 `DISCOVERED`，再按具体任务核版本、插件/规则/缓存、权限和本地健康检查；实际所需能力可用才记 `READY`。未安装、未注册或数据不足记 `DEGRADED` 并说明受影响步骤，继续适用的本地/人工替代。MCP 只使用当前宿主实际 tools/list 的名称/schema，不能根据旧表编造接口；不自动安装、联网更新或改全局配置。

## 具体工作流

1. 固定源码提交、锁文件、构建参数和待交付制品 SHA-256，分开源码依赖、实际安装依赖和最终制品组件。

2. 读取 CycloneDX/SPDX 元数据，按 purl/版本/摘要去重并追踪直接/传递关系；缺版本、未解析来源和许可证表达式分别列待核。

3. 若已有 Syft/Trivy 与本地缓存，仅用显式本地目录或镜像归档生成/比对 SBOM；禁用更新和拉取，记录扫描器与漏洞库版本，缺缓存降级不伪造零告警。

4. 逐条确认 CVE 版本范围、配置前提与调用可达性；存在组件不等于受影响，可达性未知不写不可达。

5. 沿 CI 触发→检出→依赖→构建→签名→发布走查不可信输入、最小 token 权限、runner/缓存隔离和固定 action SHA，准备修复 diff。

6. 验签同时核 subject digest、签发身份、OIDC issuer、builder 与参数；云信任策略分别校验 aud/sub/environment，签名通过不推出软件安全。

7. 将升级或构建策略修复绑定新制品摘要，对比 SBOM、功能回归、签名拒绝对照与回滚产物，保留残余风险。

## 按需加载与执行示例

先按问题读取 [references/_index.md](references/_index.md)，只加载当前阶段需要的资料；实际命令、输入输出及检查方式见 [执行衔接](references/execution.md)。该页列出的脚本同样按需加载，不在路由阶段运行目标动作。

- [sbom-sca-methodology.md](references/sbom-sca-methodology.md)
- [cicd-pipeline-security.md](references/cicd-pipeline-security.md)
- [distilled-provenance-cloud-trust.md](references/distilled-provenance-cloud-trust.md)

## 下游专业入口

- [源码安全审计、修复与回归](../source-code-audit/SKILL.md)
- [云身份、Kubernetes 与容器安全验证](../cloud-k8s-security-review/SKILL.md)
- [SAML/OIDC/OAuth 联邦身份测试](../identity-federation-review/SKILL.md)

## 交付与验收

交付：组件清单、版本/来源/许可待核项、可达性结论、管道修复、制品与信任验证记录。每项绑定输入/目标版本、方法、工具状态、原始产物定位与 SHA-256（有文件时）、预期/实测和限制。状态分为 `confirmed / candidate / inconclusive / not_tested`；工具成功退出不能代替业务或领域验收。

修复后用相同边界、正常对照与原失败场景复测；输出实际通过数/所需场景数、遗留项、负责人和复验条件。报告与案件可按 [本地案件契约](../case-evidence-review/references/case-format.md) 交接，独立的小任务不强制初始化全局案件系统。

## 能力限制

离线库有时效限制；不执行依赖安装脚本、不自动拉镜像；第三方许可证兼容性未核实就保持待核。

## 来源

迁移来源、旧源 SHA-256、改写方式、上游与许可状态见 [PROVENANCE.md](PROVENANCE.md)。本次迁移只执行本地轻量检查，未联网核验上游、运行扫描或旧样本；文档中的实施示例不是已执行结果。
