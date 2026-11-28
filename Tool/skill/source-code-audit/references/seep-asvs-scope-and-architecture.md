---
name: seep-asvs-scope-and-architecture
description: 将应用信任边界、ASVS 5.0.0 验证范围和可复核证据对齐。
scope: 白盒代码与架构审计
sources:
  - "https://github.com/OWASP/ASVS/blob/v5.0.0_release/5.0/en/0x04-Assessment_and_Certification.md"
  - "https://github.com/OWASP/ASVS/blob/v5.0.0_release/5.0/en/0x24-V15-Secure-Coding-and-Architecture.md"
  - "https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Threat_Modeling_Cheat_Sheet.md"
---

# ASVS 审计：先定范围，再下结论

**以实际构建为准。** 固定提交、构建配置、部署形态、关键依赖和审查入口。记录 ASVS `5.0.0`、目标级别和覆盖的要求编号；将「不适用」「证据不足」「未评估」分开，并写明原因。静态审计只是 ASVS 验证的一部分，不能据此宣称已通过完整评估。

1. **沿信任边界建审查清单。** 列外部主体、请求或消息、执行组件、存储、外部依赖和敏感副作用。每次跨界写下身份来源、业务授权、数据约束及失败默认值，覆盖异步任务、管理操作和批量路径。
2. **按影响和不确定性安排走查。** 优先高敏数据、跨租户、具权限副作用及高风险第三方组件；将风险与 ASVS 要求和修复责任人锁定。核对 SBOM、受信任组件来源、资源上限和更新时限，别用数量多的低风险告警掩盖边界缺口。
3. **以独立证据闭环。** 每项保存文件/符号、提交、配置、代码审阅依据和防御回归断言。跟踪例外的所有者、剩余风险、到期及复核；对看不到的部署配置明确列未知。

**失败信号**：数据流和实际代码不一致；工具扫描无告警就写通过；要求编号无版本；测试断言与修复目标无关。重审受影响流和范围矩阵，不凭结论描述补证据。

来源：[OWASP ASVS 5.0.0 评估方法](https://github.com/OWASP/ASVS/blob/v5.0.0_release/5.0/en/0x04-Assessment_and_Certification.md) · [ASVS V15 安全编码与架构](https://github.com/OWASP/ASVS/blob/v5.0.0_release/5.0/en/0x24-V15-Secure-Coding-and-Architecture.md) · [OWASP 威胁建模指南](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Threat_Modeling_Cheat_Sheet.md)
