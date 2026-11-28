---
name: digital-forensics-review
title: "数字取证、时间线与伪影分析"
description: "内存/磁盘/事件日志/PCAP、证据保全、执行痕迹、事件调查与可复核时间线。支持具体执行、证据验证和修复复测，工具先探测，缺失如实降级。"
---

# 数字取证、时间线与伪影分析

## 与原总控衔接

先由 `softseep` 判型；已完成判型的子任务沿用现有范围，不重复询问。若命中原 Windows、Android、许可或 JS 专业链，先沿用该链的桥接、质量门、工具优先级与回退；本入口补充专业方法，不替代原交付和验证流程。文中 CLI 是可用路线示例，实际执行仍优先使用适用且已暴露的 MCP。

## 触发与输入

用于：内存/磁盘/事件日志/PCAP、证据保全、执行痕迹、事件调查与可复核时间线。

输入：合法取得的镜像/转储/日志/PCAP 副本、采集记录、哈希、采集点/时区/时钟偏差、调查问题。已有授权与范围沿用会话记录；不把旧版先例或参考文档当成新授权。缺输入时先完成独立可做部分，明确依赖该输入的步骤。

## 工具探测与降级

本域候选工具：`python, vol, tshark, fls, mactime`。以下仅定位 PATH，不运行工具或连接目标：

```bash
python -c "import shutil,json; print(json.dumps({n:shutil.which(n) for n in ['python', 'vol', 'tshark', 'fls', 'mactime']}, ensure_ascii=False))"
```

路径存在记 `DISCOVERED`，再按具体任务核版本、插件/规则/缓存、权限和本地健康检查；实际所需能力可用才记 `READY`。未安装、未注册或数据不足记 `DEGRADED` 并说明受影响步骤，继续适用的本地/人工替代。MCP 只使用当前宿主实际 tools/list 的名称/schema，不能根据旧表编造接口；不自动安装、联网更新或改全局配置。

## 具体工作流

1. 登记原始介质、采集人/时间/工具和每个分片 SHA-256；工作在只读副本，派生文件另目录保存，不运行镜像中的程序。

2. 分诊格式、架构、采集完整性和时间范围；解析错误、数据不存在、已被覆盖与未采集分别记录。

3. 内存先核 Volatility 版本、OS 层和符号 GUID/age/banner；离线符号缺失写 DEGRADED，不自动联网下载。

4. 比较 pslist/psscan/pstree 和网络/映像线索；主机伪影核 Prefetch/Amcache/服务/任务与日志，单个时间戳不证明执行。

5. PCAP 关闭名称解析，按协议统计→会话→原始帧查证；重组视图保留流号、方向、缺帧/截断限制和原帧定位。

6. 保留原时间值、时区、事件语义和入库时间，校正视图用区间表达不确定偏差；关键结论至少交叉一个独立伪影。

7. 导出最小必要证据并重新计算摘要，编写可重复分析配方、调查时间线与可检测线索，交给报告和狩猎入口。

## 按需加载与执行示例

先按问题读取 [references/_index.md](references/_index.md)，只加载当前阶段需要的资料；实际命令、输入输出及检查方式见 [执行衔接](references/execution.md)。该页列出的脚本同样按需加载，不在路由阶段运行目标动作。

- [forensics-triage.md](references/forensics-triage.md)
- [distilled-symbols-timeline.md](references/distilled-symbols-timeline.md)
- [hackskills-memory-forensics-volatility-VOLATILITY_CHEATSHEET.md](references/hackskills-memory-forensics-volatility-VOLATILITY_CHEATSHEET.md)
- [hackskills-traffic-analysis-pcap.md](references/hackskills-traffic-analysis-pcap.md)

## 下游专业入口

- [威胁狩猎与检测规则工程](../threat-hunting-review/SKILL.md)
- [案件证据图、完整性与交接校验](../case-evidence-review/SKILL.md)
- [证据驱动技术报告与文档编写](../evidence-report-writing/SKILL.md)

## 交付与验收

交付：保全清单、符号/解析状态、伪影证据、时间线、IOC 语境、分析命令与限制。每项绑定输入/目标版本、方法、工具状态、原始产物定位与 SHA-256（有文件时）、预期/实测和限制。状态分为 `confirmed / candidate / inconclusive / not_tested`；工具成功退出不能代替业务或领域验收。

修复后用相同边界、正常对照与原失败场景复测；输出实际通过数/所需场景数、遗留项、负责人和复验条件。报告与案件可按 [本地案件契约](../case-evidence-review/references/case-format.md) 交接，独立的小任务不强制初始化全局案件系统。

## 能力限制

解析器成功退出不证明解释正确；缺密钥的加密流量只能给元数据结论，不提取/传播真实凭据。

## 来源

迁移来源、旧源 SHA-256、改写方式、上游与许可状态见 [PROVENANCE.md](PROVENANCE.md)。本次迁移只执行本地轻量检查，未联网核验上游、运行扫描或旧样本；文档中的实施示例不是已执行结果。
