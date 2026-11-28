---
name: seep-deserialization-trust-and-schema
description: 按输入来源、解析配置和对象构造范围审计反序列化，并提出可验收修复。
scope: 数据解析代码审计与加固
sources:
  - "https://github.com/OWASP/CheatSheetSeries/blob/16a0ed800ae13c8b2068b29845b2acadb9e8ed79/cheatsheets/Deserialization_Cheat_Sheet.md"
  - "https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Input_Validation_Cheat_Sheet.md"
---

# 反序列化：先验证来源，再约束对象构造

1. **沿入口追到调用点。** 盘点 HTTP、队列、缓存、文件导入和插件的数据生产者/可修改主体，从框架封装追到实际解析库、版本与运行选项。签名只证明所验证的来源和完整性，不能授予业务操作权限。
2. **缩小解释能力。** 对外部输入优先采用纯数据格式和显式 DTO，绑定允许的字段与固定类型，禁用隐式的通用运行时类型恢复。解析前限制字节数与适用的认证封装；按库配置深度、元素数和分配上限。安全解析后再执行模式、语义和授权校验。
3. **查失败原子性。** 适用签名的入口先确认认证资料、有效期、用途以及验证对应的确切字节，再进入可能构造对象的逻辑。修复后在单元级用合规数据及普通不匹配字段检验解析结果、拒绝和无副作用，不构造有害对象图。

**失败信号**：替换成 JSON 仍按输入选择运行时类型、签名检查在对象创建后、解析层无限制、解码失败后部分写入。记录 `来源/解析库与模式/对象和字段/资源限制/修复与验收`；无约束的对象反序列化、过量绑定与授权缺陷按各自根因区分。

来源：[OWASP 反序列化指南（固定版本）](https://github.com/OWASP/CheatSheetSeries/blob/16a0ed800ae13c8b2068b29845b2acadb9e8ed79/cheatsheets/Deserialization_Cheat_Sheet.md) · [OWASP 输入验证指南](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Input_Validation_Cheat_Sheet.md)
