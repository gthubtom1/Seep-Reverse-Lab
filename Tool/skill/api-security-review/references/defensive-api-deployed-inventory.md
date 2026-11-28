---
name: defensive-api-deployed-inventory
description: "API 库存：契约、部署状态与退役"
mode: defensive
sources:
  - "https://owasp.org/API-Security/editions/2023/en/0xa9-improper-inventory-management/#how-to-prevent"
---

# API 库存：契约、部署状态与退役

## 核查顺序

1. 对授权导出的网关路由、公开契约、部署定义按 `环境 / 服务 / 方法 / 路径 / 版本` 离线比对。
2. 将差异标记为部署未记录、文档未部署、归属不明或受限入口。保留代理重写、灰度和范围条件，不盲目归并版本。
3. 给未退役版本记录负责人、使用方、数据类别与退役日期。数据流只记录类别和目的地类型，避免写入生产凭据。

## 判读示例

例：同一个 `GET /v1/reports` 在公开契约中已删除，但老版本网关导出仍有活动规则。标「已部署未记录」，记网关规则和负责人；只有批准的退役证据才能关闭记录。

## 验收

退役须有变更记录和部署证据；删掉契约文件不等于关闭接口。
