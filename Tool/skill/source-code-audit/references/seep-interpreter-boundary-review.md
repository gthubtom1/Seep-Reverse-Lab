---
name: seep-interpreter-boundary-review
description: 在查询、进程调用和渲染等解释边界审查结构与数据分离。
scope: 输入处理审计、修复及防御回归
sources:
  - "https://github.com/OWASP/ASVS/blob/v5.0.0_release/5.0/en/0x10-V1-Encoding-and-Sanitization.md"
  - "https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Input_Validation_Cheat_Sheet.md"
---

# 解释器边界：结构固定，数据按上下文处理

**从最终解释点回查。** 列出查询、系统调用和文档渲染等边界，记录输入来源、解码、规范化、加工与持久化。来源经过存储或内部转发不自动可信；在业务层分别做类型/格式和语义验证，例如日期能被解析不代表时间范围合法。

| 解释边界 | 优先修复 | 可验收记录 |
|---|---|---|
| 数据库查询 | 值走参数绑定；字段名、排序等结构从受信映射选取 | 用替身记录固定查询结构和分离的参数 |
| 进程调用 | 优先替换为库函数；确有需要时固定工具、关闭 shell 解释并用结构化参数 | 普通合规值不改变执行结构，未知选项不执行 |
| 视图/文档 | 使用与输出位置相符的编码和框架安全 API；富文本交给受审清洗 | 检查最终输出上下文、文本节点及编码边界 |

**失败信号**：结构拼接和参数绑定混用、复用不匹配的编码、后续重复解码、用字符黑名单代替结构/数据隔离。提交时记录边界、修复点和对照断言；具体 CWE 按解释器和已证据化根因选择，不凭告警标题贴标签。

来源：[OWASP ASVS 5.0.0 V1.2](https://github.com/OWASP/ASVS/blob/v5.0.0_release/5.0/en/0x10-V1-Encoding-and-Sanitization.md) · [OWASP 输入验证指南](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Input_Validation_Cheat_Sheet.md)
