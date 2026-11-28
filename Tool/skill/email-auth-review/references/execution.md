# 原始邮件解析与认证判断

运行目录约定：以下 `scripts/`、`examples/` 相对本技能根目录；实际案件/题包/输出使用用户项目的明确路径。仅执行当前任务需要且前提已满足的命令，文档示例不自动运行。

```bash
python scripts/inspect_eml.py examples/sample.eml
```

脚本使用 Python email 标准库，输出地址头、Received 数量、认证结果头和 MIME 类型，仅解析不访问 DNS/URL、不渲染附件。Authentication-Results 作为“头中声称”，可信性需人工结合网关边界，脚本不会替你验 DKIM。

DMARC 判断：SPF pass 且 envelope 域与 Header From 对齐，或 DKIM pass 且 d= 与 Header From 对齐；只要一种满足即可。relaxed 对齐按组织域解释，不能简单字符串后缀匹配（公共后缀边界需可靠 PSL）。转发可能使 SPF 失败，DKIM 受正文/头改写影响；ARC 信任不是自动 DMARC pass。

在线 DNS 只在批准范围执行 `dig TXT example.org`、`dig TXT _dmarc.example.org` 和已知 selector；本次迁移不运行。保存查询时刻和原始响应，不能拿当前记录解释数月前邮件。

BCC/Reply-To 差异、相似域、附件类型和诱导语是调查信号；认证通过只证明对应域控制，不证明发件人意图良性。外部 urlscan 上传可能公开敏感 URL，优先已有本地导出；普通测试邮件仅向已授权测试信箱发送。
