# XPC、权限与动态证据

从 Info.plist 的 helper/service 声明和代码中的连接/监听器建立 client→XPC→privileged action 图。按系统提供的 audit token/身份与实际校验代码追授权，不以进程名或消息自报路径当调用者真实性。

逐条消息记录字段类型/大小、可调用 selector、反序列化限制、允许身份和错误无副作用。Library Validation、Hardened Runtime、sandbox entitlement 与 TCC 是不同层，不能由一项开启推出其他项安全。

动态用允许的测试进程：LLDB 定位模块和 slide，断接收函数与敏感操作，记录参数→分支→结果；fs_usage/log 的时窗和权限缺口单列。修改签名/entitlements 或库加载条件会改变环境，结果不能回写为原件默认行为。

交付代码定位、真实/推断边界、修复建议与允许/拒绝测试；本页不提供持久化、TCC 绕过或进程注入载荷。
