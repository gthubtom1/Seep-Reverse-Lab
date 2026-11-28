---
name: seep-endpoint-artifact-baseline
description: 对照正常应用活动、文件身份和端点记录，明确各来源的观测边界。
scope: 仅遥测与检测验证，不作默认建议
classification: 高级 · 仅限授权自用研究
sources:
  - "https://learn.microsoft.com/en-us/sysinternals/downloads/sigcheck"
  - "https://learn.microsoft.com/en-us/sysinternals/downloads/procmon"
  - "https://www.microsoft.com/en-us/research/project/detours/"
---

# 端点文件身份与正常活动基线

**高级 · 仅限授权自用研究**

**仅遥测与检测验证，不作默认建议**

1. **锁定输入。** 对已批准制品用本地 Sigcheck 记录 SHA-256、版本、签名链和时间戳；与发布清单交叉核对，区分文件名与身份。哈希和文件均不外发；离线验证状态不足时明确注明。
2. **建立正常活动对照。** 为既有的正常应用启动或保存操作建立参考记录：设备、时间窗口、软件版本、触发者角色、预期文件/注册表结果。用已有 Procmon 日志的原生格式复核进程树及 `Operation / Path / Result`，保留显示筛选前的记录。
3. **区分观测层。** 应用日志表达业务结果，Procmon 表达系统操作，厂商诊断表达组件自身所见。API 插桩信号仅代表对应函数边界的观测；正常诊断和兼容组件也可插桩。差异先按更新、组件版本和证据范围归因，未知项保持未定。

**失败信号**：不同构建误用同一基线；链过期或缺验证上下文；单条操作失败被当作最终业务失败；以单一厂商信号定性。归档参考操作、三方原始记录位置和待核差异。

来源：[Sysinternals Sigcheck](https://learn.microsoft.com/en-us/sysinternals/downloads/sigcheck) · [Sysinternals Process Monitor](https://learn.microsoft.com/en-us/sysinternals/downloads/procmon) · [Microsoft Research 插桩观测背景](https://www.microsoft.com/en-us/research/project/detours/)
