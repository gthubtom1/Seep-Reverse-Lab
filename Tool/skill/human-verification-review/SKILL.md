---
name: human-verification-review
title: "人机校验集成、坐标与票据验证"
description: "自有验证码测试、滑块/点选/旋转坐标误差、Pointer Events、挑战状态与令牌生命周期。支持具体执行、证据验证和修复复测，工具先探测，缺失如实降级。"
---

# 人机校验集成、坐标与票据验证

## 与原总控衔接

先由 `softseep` 判型；已完成判型的子任务沿用现有范围，不重复询问。若命中原 Windows、Android、许可或 JS 专业链，先沿用该链的桥接、质量门、工具优先级与回退；本入口补充专业方法，不替代原交付和验证流程。文中 CLI 是可用路线示例，实际执行仍优先使用适用且已暴露的 MCP。

## 触发与输入

用于：自有验证码测试、滑块/点选/旋转坐标误差、Pointer Events、挑战状态与令牌生命周期。

输入：自有/授权测试页、原始图片与标注、显示尺寸/bounding box/DPR、事件导出、测试模式与脱敏服务端结果。已有授权与范围沿用会话记录；不把旧版先例或参考文档当成新授权。缺输入时先完成独立可做部分，明确依赖该输入的步骤。

## 工具探测与降级

本域候选工具：`python, node`。以下仅定位 PATH，不运行工具或连接目标：

```bash
python -c "import shutil,json; print(json.dumps({n:shutil.which(n) for n in ['python', 'node']}, ensure_ascii=False))"
```

路径存在记 `DISCOVERED`，再按具体任务核版本、插件/规则/缓存、权限和本地健康检查；实际所需能力可用才记 `READY`。未安装、未注册或数据不足记 `DEGRADED` 并说明受影响步骤，继续适用的本地/人工替代。MCP 只使用当前宿主实际 tools/list 的名称/schema，不能根据旧表编造接口；不自动安装、联网更新或改全局配置。

## 具体工作流

1. 区分是否出题、题面形态与前置挑战，记录厂商/集成版本和测试模式；无服务端证据时不从现象推测失败层。

2. 建立原图像素→CSS→屏幕物理像素映射，记录元素偏移、缩放、裁剪与初始滑块位置；坐标换算必须匹配实际控件定义。

3. 在本地标注题面上评估定位/顺序/角度误差，可选 OpenCV/OCR 仅在实际安装后使用，阈值按样本标定，不宣称通用正确率。

4. 核 pointerId、down/move/up/cancel、捕获对象、合并/预测事件与时间基准；用测试页确定事件是否到达，不生成拟人规避轨迹。

5. 分开 challenge 创建、前端完成、票据签发、服务端验证与最终业务接受；票据值只留本地摘要。

6. 自有集成按正常、过期、重复、错 session/action/hostname 做对照，分别使用独立测试票据控制历史，不将同错误码直接解释为过期。

7. 按形态/版本/时间窗给出计数和误差分布，修复坐标或状态绑定后回归；前端通过不能替代服务端与业务验收。

## 按需加载与执行示例

先按问题读取 [references/_index.md](references/_index.md)，只加载当前阶段需要的资料；实际命令、输入输出及检查方式见 [执行衔接](references/execution.md)。该页列出的脚本同样按需加载，不在路由阶段运行目标动作。

- [01-types-and-judgment.md](references/01-types-and-judgment.md)
- [02-recognition.md](references/02-recognition.md)
- [03-trajectory.md](references/03-trajectory.md)
- [04-evidence-ticket-pow.md](references/04-evidence-ticket-pow.md)
- [05-drift-and-monitoring.md](references/05-drift-and-monitoring.md)

## 下游专业入口

- [浏览器业务流程自动化与证据 QA](../browser-workflow-qa/SKILL.md)
- [授权数据采集、解析与质量工程](../data-collection-review/SKILL.md)
- [API 契约、授权与业务安全测试](../api-security-review/SKILL.md)

## 交付与验收

交付：坐标换算与误差、事件到达记录、挑战状态表、票据正负对照与回归。每项绑定输入/目标版本、方法、工具状态、原始产物定位与 SHA-256（有文件时）、预期/实测和限制。状态分为 `confirmed / candidate / inconclusive / not_tested`；工具成功退出不能代替业务或领域验收。

修复后用相同边界、正常对照与原失败场景复测；输出实际通过数/所需场景数、遗留项、负责人和复验条件。报告与案件可按 [本地案件契约](../case-evidence-review/references/case-format.md) 交接，独立的小任务不强制初始化全局案件系统。

## 能力限制

不提供第三方代过、打码、养号、环境伪装或人形轨迹规避；测试钥匙通过不证明生产风险评分通过。

## 来源

迁移来源、旧源 SHA-256、改写方式、上游与许可状态见 [PROVENANCE.md](PROVENANCE.md)。本次迁移只执行本地轻量检查，未联网核验上游、运行扫描或旧样本；文档中的实施示例不是已执行结果。
