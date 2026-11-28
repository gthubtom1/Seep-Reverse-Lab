# Burp/Reqable MCP 的流量与验证衔接

原版的私有扩展路径和固定工具数量不再作为依赖。当前宿主先枚举实际工具 schema，选择只读历史/详情/导出，再根据授权选择单条重放；缺服务为 DEGRADED。

读取代理历史要限定目标、时间和条数，证据保留原请求索引。修改请求一次只改变一个参数，结果比较状态、响应语义与业务副作用。返回 200 不等于授权通过，响应变长也不是漏洞证明。OOB 回连需要排除浏览器、代理和安全产品来源，DNS 回连不证明执行。

操作结束复位本次临时 handler/代理规则并保留日志，不清空代理历史。认证 token 只从宿主安全配置传递，不写命令行或报告。官方接入文档：https://portswigger.net/burp/documentation/desktop/mcp-server ；Reqable 来源：https://github.com/reqable/reqable-mcp-server 。本迁移未联网验证接口状态。
