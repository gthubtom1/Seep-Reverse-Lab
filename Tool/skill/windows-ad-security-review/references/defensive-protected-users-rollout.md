---
name: defensive-protected-users-rollout
description: "Protected Users：上线前的兼容性审计"
mode: defensive
sources:
  - "https://learn.microsoft.com/en-us/windows-server/security/credentials-protection-and-management/protected-users-security-group"
---

# Protected Users：上线前的兼容性审计

## 核查顺序

1. 将人类管理账户、服务账户和计算机账户分开；从设备版本、域功能级别和认证依赖清单确认前提。
2. 将客户端侧凭据缓存限制与域控制器侧的 NTLM、Kerberos 加密、委派和票据限制分列。组成员身份本身不证明全部限制生效。
3. 先在隔离环境用测试账户验证常见管理操作与应急入口；在扩大范围前记录失败事件、回退门槛和负责人。

## 判读示例

若测试账户只在旧管理设备上失败，先比较同一个账户在受支持设备的结果，再核对域控记录和旧设备依赖的认证方式。记录具体版本及受影响入口；应急通道尚未演练时停止扩大试点。

## 验收

把依赖旧认证的路径单列；用客户端与域控日志对齐失败时间与设备，不把所有失败归给组策略。
