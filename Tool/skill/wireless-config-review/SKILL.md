---
name: wireless-config-review
title: "无线配置、管理帧与隔离验证"
description: "Wi-Fi/WPA2/WPA3/802.1X、PMF、流氓 AP 线索、访客隔离与授权实验 AP 测试。支持具体执行、证据验证和修复复测，工具先探测，缺失如实降级。"
---

# 无线配置、管理帧与隔离验证

## 与原总控衔接

先由 `softseep` 判型；已完成判型的子任务沿用现有范围，不重复询问。若命中原 Windows、Android、许可或 JS 专业链，先沿用该链的桥接、质量门、工具优先级与回退；本入口补充专业方法，不替代原交付和验证流程。文中 CLI 是可用路线示例，实际执行仍优先使用适用且已暴露的 MCP。

## 触发与输入

用于：Wi-Fi/WPA2/WPA3/802.1X、PMF、流氓 AP 线索、访客隔离与授权实验 AP 测试。

输入：精确 SSID/BSSID/频道/场地、控制器与 RADIUS 配置、被动抓包、测试终端和批准实验范围。已有授权与范围沿用会话记录；不把旧版先例或参考文档当成新授权。缺输入时先完成独立可做部分，明确依赖该输入的步骤。

## 工具探测与降级

本域候选工具：`python, tshark, iw`。以下仅定位 PATH，不运行工具或连接目标：

```bash
python -c "import shutil,json; print(json.dumps({n:shutil.which(n) for n in ['python', 'tshark', 'iw']}, ensure_ascii=False))"
```

路径存在记 `DISCOVERED`，再按具体任务核版本、插件/规则/缓存、权限和本地健康检查；实际所需能力可用才记 `READY`。未安装、未注册或数据不足记 `DEGRADED` 并说明受影响步骤，继续适用的本地/人工替代。MCP 只使用当前宿主实际 tools/list 的名称/schema，不能根据旧表编造接口；不自动安装、联网更新或改全局配置。

## 具体工作流

1. 明确场地与 BSSID 白名单、频道/功率限制和邻网排除，区分 AP 配置、空口观测和终端实际协商。

2. 从控制器导出检查 WPA/AKM/密码套件、WPA3 transition、PMF、WPS、管理面权限及补丁；导出不得包含共享密钥。

3. 离线筛选 Beacon/Probe/Association/认证帧，记录 BSSID、RSN 能力和协商结果；字段名先用本地 tshark -G fields 核对。

4. 企业 802.1X 检查 EAP 方法、服务器证书链与名称验证、客户端信任分发和 RADIUS 失败日志，不索取用户密码。

5. 在已批准实验 AP/测试终端执行正常关联、错误服务端证书拒绝、访客到内部测试服务拒绝与合法 DNS/门户访问。

6. 将同名 SSID/异常 BSSID 仅作候选，关联控制器资产、位置与历史变更后定性；去认证帧出现不单独证明攻击归属。

7. 给出加密/PMF/访客隔离修复和兼容性回归，保存配置前后及终端与控制器两端证据。

## 按需加载与执行示例

先按问题读取 [references/_index.md](references/_index.md)，只加载当前阶段需要的资料；实际命令、输入输出及检查方式见 [执行衔接](references/execution.md)。该页列出的脚本同样按需加载，不在路由阶段运行目标动作。

- [wireless-lab-rules.md](references/wireless-lab-rules.md)

## 下游专业入口

- [SAML/OIDC/OAuth 联邦身份测试](../identity-federation-review/SKILL.md)
- [数字取证、时间线与伪影分析](../digital-forensics-review/SKILL.md)
- [授权红队与紫队演练总控](../red-team-exercise-review/SKILL.md)

## 交付与验收

交付：配置与空口对照、EAP 信任与隔离测试、候选 AP 核验、修复兼容性记录。每项绑定输入/目标版本、方法、工具状态、原始产物定位与 SHA-256（有文件时）、预期/实测和限制。状态分为 `confirmed / candidate / inconclusive / not_tested`；工具成功退出不能代替业务或领域验收。

修复后用相同边界、正常对照与原失败场景复测；输出实际通过数/所需场景数、遗留项、负责人和复验条件。报告与案件可按 [本地案件契约](../case-evidence-review/references/case-format.md) 交接，独立的小任务不强制初始化全局案件系统。

## 能力限制

不默认切监听模式或主动发射；不迁入去认证、假 AP 凭据捕获、密码破解链。仅配置支持不能证明客户端已协商。

## 来源

迁移来源、旧源 SHA-256、改写方式、上游与许可状态见 [PROVENANCE.md](PROVENANCE.md)。本次迁移只执行本地轻量检查，未联网核验上游、运行扫描或旧样本；文档中的实施示例不是已执行结果。
