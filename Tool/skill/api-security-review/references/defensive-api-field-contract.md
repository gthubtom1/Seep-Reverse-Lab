---
name: defensive-api-field-contract
description: "API 字段契约：响应与写入分别授权"
mode: defensive
sources:
  - "https://owasp.org/API-Security/editions/2023/en/0xa3-broken-object-property-level-authorization/#how-to-prevent"
---

# API 字段契约：响应与写入分别授权

## 核查顺序

1. 分列公开、按角色读取、内部和允许写入字段；列表、导出、日志和详情分别核对数据边界。
2. 比对公开契约与服务端 DTO 映射。验证写入只接受明确允许的字段；关注 PATCH、嵌套、批量和派生对象是否一致。
3. 在隔离的映射和序列化测试中使用合成记录，区分忽略、拒绝和错误三种约定；不检查真实记录。

## 判读示例

用合成账单验证列表返回的 `status` 可读，但只有明确授权的操作可变更；普通更新 DTO 含有同名字段时，分别复核契约映射和授权，不靠文档是否展示判断。

## 验收

记录角色、DTO 位置、契约版本与测试证据。字段未出现在公开文档不等于运行时不会返回它。
