---
name: seep-authorization-policy-and-effects
description: 从受保护业务动作回溯授权决策，验证决策和实际副作用一致。
scope: 授权代码审计与加固
sources:
  - "https://github.com/OWASP/ASVS/blob/v5.0.0_release/5.0/en/0x17-V8-Authorization.md"
  - "https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Authorization_Cheat_Sheet.md"
  - "https://cwe.mitre.org/data/definitions/862.html"
  - "https://cwe.mitre.org/data/definitions/863.html"
---

# 授权审计：对齐主体、对象和副作用

**从实效边界倒查。** 对每个受保护的读写、导出或后台任务写 `原始主体 / 委托 / 功能 / 租户与对象 / 字段 / 业务状态 / 决策位置 / 副作用`。认证回答是谁，功能授权不覆盖对象或字段；服务账号可执行不等于其代表的原始主体有权。

- **查所有入口。** 正常 API、批处理、消息消费、缓存和内部调用都应在可信服务层执行对应校验。查询限定租户与对象，输出/更新字段用白名单，策略缺值/超时默认拒绝；拒绝不应改变数据、发任务或产生对外请求。
- **查决策时点。** 角色变更、委托结束、资源状态变化后，关注旧缓存、令牌和排队任务的剩余权限。按实际生效位置和持久化边界核对，不能用界面隐藏、错误码或方法名证明有授权。
- **按根因归类及验收。** 缺少所需检查考虑 CWE-862；检查存在但对象、约束或时点错误考虑 CWE-863，有更具体条目时优先。修复后在策略层用合成主体和普通对象覆盖允许、拒绝、配置异常及无副作用断言；不对既有目标发起绕过验证。

**失败信号**：同角色跨对象全部放行、仅前端检查、授权和写入使用不同对象、拒绝后任务已入队。记录受影响代码位置、修复提交及回归结果。

来源：[OWASP ASVS V8 授权](https://github.com/OWASP/ASVS/blob/v5.0.0_release/5.0/en/0x17-V8-Authorization.md) · [OWASP 授权指南](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Authorization_Cheat_Sheet.md) · [MITRE CWE-862](https://cwe.mitre.org/data/definitions/862.html) · [MITRE CWE-863](https://cwe.mitre.org/data/definitions/863.html)
