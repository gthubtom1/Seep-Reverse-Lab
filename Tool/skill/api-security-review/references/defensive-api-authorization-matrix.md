---
name: defensive-api-authorization-matrix
description: "API 授权矩阵：业务功能与对象"
mode: defensive
sources:
  - "https://owasp.org/API-Security/editions/2023/en/0xa1-broken-object-level-authorization/#how-to-prevent"
  - "https://owasp.org/API-Security/editions/2023/en/0xa5-broken-function-level-authorization/#how-to-prevent"
---

# API 授权矩阵：业务功能与对象

## 核查顺序

1. 建 `角色 / 动作 / 对象归属 / 租户关系 / 期望决定` 矩阵。分别列出普通、管理和后台入口；能执行某功能不代表能对任意对象执行。
2. 定位服务端授权点与数据范围约束，覆盖嵌套路由、批量操作和后台入口。读取、更新、删除分别检查。
3. 查现有策略单测是否覆盖默认拒绝、租户上下文缺失及角色变化。仅用本地合成对象核验策略，不调用目标接口。

## 判读示例

例如「租户编辑者」对本租户草稿可更新，但对已归档对象无权编辑。单测分别断言两种对象状态，并检查拒绝路径不写数据、不投递后台任务；接口都带认证不能覆盖这两条差异。

## 验收

矩阵每行链接策略实现、现有测试及审计字段。页面隐藏或入口只检查角色不证明对象控制已落实。
