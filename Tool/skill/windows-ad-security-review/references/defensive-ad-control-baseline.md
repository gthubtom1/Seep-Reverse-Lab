---
name: defensive-ad-control-baseline
description: "AD 基线：核对管理路径和域控恢复"
mode: defensive
sources:
  - "https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/security-best-practices/best-practices-for-securing-active-directory"
---

# AD 基线：核对管理路径和域控恢复

## 核查顺序

1. 按高权限身份、管理主机、域控和备份系统划分范围。从已有资产、组成员和策略快照记录负责人、允许登录路径和例外时限。
2. 在管理工作站、域控、成员机上分别比对实际生效的 GPO 结果、作用范围与更新时间。配置名称相同不代表值一样；域控证据也不能替代成员机证据。
3. 检查最近一次恢复演练是否记录恢复点、授权链、业务功能复验和日志恢复。只有备份文件存在不算演练通过。

## 判读示例

假设同名「管理员工作站基线」已链接到两个 OU，但某个 OU 的策略结果仍允许高权限账号登录普通成员机。结论写成「策略已发布，成员机的登录范围未达到基线」，同时提供策略结果时间和隔离范围，避免把发布成功当成实施完成。

## 验收

每项交付 `期望范围 / 实际证据 / 例外 / 负责人`。缺日志或未演练的控制项记「未知」。
