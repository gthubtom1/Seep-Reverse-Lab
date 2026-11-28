# 24 域迁移的本地验证记录

范围仅限本次指定的 24 个目录。旧源固定为 `2d84c02d1387d78cbd735d53fa1395757539bd23`，全程以 git show 读取，不修改源工作树。没有安装依赖、联网、扫描目标、运行旧样本或启动浏览器/MCP。

## 功能检查

29 组检查 PASS、0 FAIL；其中案件校验器 13 项回归全部通过，无跳过。正负对照覆盖 API 拒绝回归、嵌套 SBOM 重复/缺版本、Agent 租户/工具/预算/审批变化、独立 hashlib 对照、邮件认证头保持为未验证声明、五种显式 CTF 转换与非法输入、坐标 DPR 与非有限值、JSONL 坏行/缺字段/重复键/结构分布/记录预算、图表缺后端/旧输出/源覆盖。

图表仅生成合成图源及 SVG 副本，未调用外部渲染器；浏览器 fixture 只做 Node 语法检查，不声称浏览器可用。真实云、AD、端点、扫描器、模型、MCP、在线邮件与采集链均为 not_tested，须在使用时探测并验证。

详细 fixture 检查结果见 [migration-check-results.json](../evidence/migration-check-results.json)。这些是离线辅助功能检查，不能证明真实目标安全。

## 静态和来源检查

逐目录检查 SKILL frontmatter name、触发/输入/工具/流程/下游/验收/限制段、相对文件链接、Python AST 与 JSON 语法。来源清单覆盖旧 SKILL、参考索引、选定资料与迁入脚本的固定 git blob SHA-256；每域 migration-manifest.json 记录交付文件 SHA-256，清单自身不自哈希。

原根 LICENSE 已与目标根 LICENSE 字节摘要对上；原头声明的 MIT/CC-BY-SA 4.0 分别保留署名和链接，未联网核上游权利链，未知许可保持待核。

全量链接与 SHA 最终结果由完成收尾时的本地检查报告确认，见 [integrity-results.json](../evidence/integrity-results.json)。
