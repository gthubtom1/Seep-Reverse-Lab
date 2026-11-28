# AD 配置导出、事件与试点

运行目录约定：以下 `scripts/`、`examples/` 相对本技能根目录；实际案件/题包/输出使用用户项目的明确路径。仅执行当前任务需要且前提已满足的命令，文档示例不自动运行。

对已有事件 XML 解析字段，避免英文显示消息受语言版本影响。已有 PowerShell 可读取批准副本：

```powershell
Get-WinEvent -Path '.\exports\Security.evtx' -FilterXPath '*[System[(EventID=4769 or EventID=5136)]]' | Select-Object -First 20 | ForEach-Object { $_.ToXml() }
```

不执行旧凭据/中继工具链。若需现网只读配置，由有权限管理端限定 OU/组导出：

```powershell
# 已有 ActiveDirectory 模块且对象在范围内
Get-ADGroupMember -Identity 'Lab-Test-Group' | Select-Object objectClass,SID,distinguishedName
# 仅生成当前主机策略报告，不改策略
# gpresult /h .\exports\gpresult.html
```

AD CS 核查表：模板 owner/ACL、可申请主体、EKU/用途、subject 来源、经理批准、签名要求、CA 发布范围、证书映射/补丁版本。候选弱点需列完整前提，不仅凭“ESC”标签给利用结论。

组审计按 SID 和作用域选 4728/4732/4756，5136 旧值删除/新值添加通过操作关联 ID 配对；缺旧值就标未采集。4769 的 TGS 请求不证明访问服务成功。Protected Users 用隔离测试账号与受支持设备试点，对旧认证依赖列失败/回退，不直接批量加生产管理员。
