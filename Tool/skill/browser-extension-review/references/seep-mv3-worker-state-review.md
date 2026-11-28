---
name: seep-mv3-worker-state-review
description: 从 MV3 后台工作线程的生命周期核对状态恢复、初始化和事件证据。
scope: 扩展源码与现有诊断记录审阅
sources:
  - "https://developer.chrome.com/docs/extensions/develop/concepts/service-workers/lifecycle"
---

# MV3 后台：状态应能在重启后恢复

**后台不是常驻进程。** 对照 manifest 的后台入口、最低 Chrome 版本及源码监听器，分清安装/更新、配置文件启动、唤醒与空闲终止。不同版本的生命周期行为有差异，单一时间阈值或调试记录不代表所有版本。

- **拆解初始化。** 事件监听器应及时注册；事件处理所需的设置或策略应在处理动作前加载并校验。记录初始化失败的安全默认值，避免因数据尚未读到而放宽策略。
- **状态按耐久性选存储。** 全局变量在 worker 终止后丢失；按需要区分会话、持久和受管理配置。持久化前标出敏感字段、访问范围和迁移方式。用事务或幂等标识处理可重试操作，避免重启造成重复写入。
- **复核证据。** 在现有诊断日志或无外部依赖的单元测试中对照正常事件、读配置异常和恢复流程。保留版本、事件名、恢复后的状态版本和结果；一段空闲期的日志缺失不证明无事件发生。

**失败信号**：访问决策只存全局变量；设置加载失败默认放行；更新后状态版本写乱或同一操作被重复执行；依赖后台常驻来规避状态恢复。

来源：[Chrome 扩展 service worker 生命周期](https://developer.chrome.com/docs/extensions/develop/concepts/service-workers/lifecycle)
