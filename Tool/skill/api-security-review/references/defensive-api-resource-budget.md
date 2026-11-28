---
name: defensive-api-resource-budget
description: "API 资源预算：限额、重试和计费"
mode: defensive
sources:
  - "https://owasp.org/API-Security/editions/2023/en/0xa4-unrestricted-resource-consumption/#how-to-prevent"
---

# API 资源预算：限额、重试和计费

## 核查顺序

1. 分开入口请求数与业务成本，按主体、租户和服务记录请求大小、并发、超时、分页及各自的执行点。
2. 对后台或第三方计费动作检查去重、超时、重试上限和告警，确认代理与应用不会叠加重试造成重复计费。
3. 用配置证据和隔离的组件测试核对正常及合法边界；记录超限错误契约、成本单位和监控指标，无需对在线服务施压。

## 判读示例

例如报表导出同时消耗队列槽和对象存储，网关限流通过只能说明入口次数受控。复核工作队列并发、产物大小上限和计费监控，再分别记录每层证据。

## 验收

输出 `动作 / 预算范围 / 执行点 / 指标 / 负责人`；区分未配置与尚未验证。
