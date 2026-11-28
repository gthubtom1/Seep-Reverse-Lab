# Craft 路线：Study → Build → Check → refine → Ready

保留与规格路线不同的迭代方式，但证据与验收共用。

1. Study：汇总已接受的行为证据，每条 confidence/coverage/limitations；clean-room 只见行为，Deep 可在允许范围读原实现，明确模式。
2. Build：在独立成果工程编写实现，保留源码、锁文件、资源与可运行入口。可用 rebuild/app、checks/round-N 等布局；不虚构 craft.json schema/版本，不要求 Craft CLI 才能工作。
3. Check：分别检查构建/自身测试、约定交互/视觉、原版行为对照；读取 mechanics 表或一次截图相似不算对照通过。每轮保存真实命令、输出、差距和 unknown。
4. refine：按差距回实现或回原专业分析补规格；默认至多 5 轮，可按已有预算调整。连续两轮无实质改动/同一未知阻塞则停止无效循环，交付缺口，不用 Ready 掩盖。
5. Ready：交付工程、产物、回归、证据与差距；只代表本轮交付状态，行为等价范围由独立验收决定。

外部 Craft/Builder 仅在实际能力与任务选择支持时使用，选定一名代码写者，返回 diff/check/unknown 给主流程接收。缺 CLI 直接使用当前编程、构建、测试能力，不装后端、不另起调查链。来源为旧 craft-rebuild 的同名路线，已移除全局审批与工作台路径依赖。
