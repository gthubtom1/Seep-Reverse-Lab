# 本地 Evidence → Finding → Path 衔接

Evidence 为观察，Finding 为证据支持的解释，Path 为验证/调用/解题过程，三者使用稳定 ID。完整字段见 [case-format.md](case-format.md)。

每条 Finding 至少引用一个现存 Evidence，确认结论应有独立证据或写清单一来源限制。两张相同输出截图不算两种独立观察。路径终点不能超出证据支持的权限/数据/行为。

旧全局案件辅助器和缺失规则不作为依赖；按本地格式人工写 Markdown，用本目录 Python 校验器只读检查，不执行 repro_command。哈希完整性与结论真实性分别复核。
