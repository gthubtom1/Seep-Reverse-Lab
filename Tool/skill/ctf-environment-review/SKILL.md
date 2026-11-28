---
name: ctf-environment-review
title: "本地 CTF 题包分析与解题衔接"
description: "已提供附件题包、离线编码/古典密码/抓包/镜像题、复现脚本、解题 writeup 与隔离检查。支持具体执行、证据验证和修复复测，工具先探测，缺失如实降级。"
---

# 本地 CTF 题包分析与解题衔接

## 与原总控衔接

先由 `softseep` 判型；已完成判型的子任务沿用现有范围，不重复询问。若命中原 Windows、Android、许可或 JS 专业链，先沿用该链的桥接、质量门、工具优先级与回退；本入口补充专业方法，不替代原交付和验证流程。文中 CLI 是可用路线示例，实际执行仍优先使用适用且已暴露的 MCP。

## 触发与输入

用于：已提供附件题包、离线编码/古典密码/抓包/镜像题、复现脚本、解题 writeup 与隔离检查。

输入：用户提供的题目描述与本地附件、文件哈希、flag 约定、资源上限、可用解析器及明确允许的运行环境。已有授权与范围沿用会话记录；不把旧版先例或参考文档当成新授权。缺输入时先完成独立可做部分，明确依赖该输入的步骤。

## 工具探测与降级

本域候选工具：`python, file, tshark, fls`。以下仅定位 PATH，不运行工具或连接目标：

```bash
python -c "import shutil,json; print(json.dumps({n:shutil.which(n) for n in ['python', 'file', 'tshark', 'fls']}, ensure_ascii=False))"
```

路径存在记 `DISCOVERED`，再按具体任务核版本、插件/规则/缓存、权限和本地健康检查；实际所需能力可用才记 `READY`。未安装、未注册或数据不足记 `DEGRADED` 并说明受影响步骤，继续适用的本地/人工替代。MCP 只使用当前宿主实际 tools/list 的名称/schema，不能根据旧表编造接口；不自动安装、联网更新或改全局配置。

## 具体工作流

1. 固定题目描述和附件清单/摘要，先识别文件头、长度与格式，不运行题包程序、安装依赖或启动编排系统。

2. 检查压缩目录和解包边界、绝对路径/父路径/链接及解压体积；需要运行题目时先准备已批准隔离环境，网络默认关闭。

3. 按现有材料分类：编码/古典密码走本地转换，PCAP 按帧与流取证，镜像按分区偏移枚举；二进制或源码题只交给实际存在的专业入口。

4. 建立可证伪解题假设，逐层保留输入/输出摘要、偏移和转换配方；不因出现 flag 字样就认定最终答案。

5. 使用有明确次数/输出大小限制的解码与小型数学推导，解码结果作为数据而非脚本；失败记录候选与排除依据。

6. 在题目已提供的校验器或格式/摘要约束下验证候选；本地可重复结果与远程提交成功分开，缺服务不编造 flag。

7. 输出独立可复现 solve 脚本/步骤、输入摘要、资源要求和 writeup，保留隔离/依赖缺口。

## 按需加载与执行示例

先按问题读取 [references/_index.md](references/_index.md)，只加载当前阶段需要的资料；实际命令、输入输出及检查方式见 [执行衔接](references/execution.md)。该页列出的脚本同样按需加载，不在路由阶段运行目标动作。

- [seep-ctf-isolation-review.md](references/seep-ctf-isolation-review.md)
- [seep-offline-image-and-transform-evidence.md](references/seep-offline-image-and-transform-evidence.md)
- [seep-offline-pcap-evidence.md](references/seep-offline-pcap-evidence.md)
- [ctfskills-ctf-crypto-classic-ciphers.md](references/ctfskills-ctf-crypto-classic-ciphers.md)
- [ctfskills-ctf-misc-encodings.md](references/ctfskills-ctf-misc-encodings.md)

## 下游专业入口

- [数字取证、时间线与伪影分析](../digital-forensics-review/SKILL.md)
- [源码安全审计、修复与回归](../source-code-audit/SKILL.md)
- [证据驱动技术报告与文档编写](../evidence-report-writing/SKILL.md)

## 交付与验收

交付：题包清单、分析假设、转换/解析证据、可复现解题过程与候选校验。每项绑定输入/目标版本、方法、工具状态、原始产物定位与 SHA-256（有文件时）、预期/实测和限制。状态分为 `confirmed / candidate / inconclusive / not_tested`；工具成功退出不能代替业务或领域验收。

修复后用相同边界、正常对照与原失败场景复测；输出实际通过数/所需场景数、遗留项、负责人和复验条件。报告与案件可按 [本地案件契约](../case-evidence-review/references/case-format.md) 交接，独立的小任务不强制初始化全局案件系统。

## 能力限制

不迁入 CTF 编排整套系统、不接未知远程靶机、不盲拷 payload；解码器不是通用二进制沙箱。

## 来源

迁移来源、旧源 SHA-256、改写方式、上游与许可状态见 [PROVENANCE.md](PROVENANCE.md)。本次迁移只执行本地轻量检查，未联网核验上游、运行扫描或旧样本；文档中的实施示例不是已执行结果。
