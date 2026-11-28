# iOS 包体、元数据与调用恢复

从本地 IPA 列 ZIP 条目后提取到专用目录，拒绝越界路径与外指链接。逐个 app/appex/framework 读取 Info.plist、签名与 entitlements；不同组件不合并权限。

用 `lipo -info AppBinary` 查切片，`otool -hv/-l/-L` 查架构、加载命令和依赖，`nm` 保留原符号后使用 swift-demangle。FAT 是多架构容器，是否加密以各切片 LC_ENCRYPTION_INFO(_64) 的 cryptoff/cryptsize/cryptid 为线索，核对区间有效性。获取可读代码后再反汇编，未解密范围不作算法结论。

ObjC 先追 selector→类/父类/元类→实现地址→调用者；class-dump 只恢复部分接口。Swift 查 `__swift5_*`、类型元数据和 witness table；纯 Swift 方法未必可由 ObjC 枚举。记录运行时重绑定、动态加载时机。

动态仅在具备运行、调试与设备条件的测试应用上用 LLDB/Frida：断业务入口，核参数、对象类型与返回；单次快照不证明后续加载也被覆盖。无法附加时先查签名、Developer Mode、镜像/调试资格和系统版本，再归因于反调试。

交付每切片的地址基准、签名/加密/可调试状态、关键类型与消息调用链。提取到 IPA 不等于已恢复源码或已能独立运行。

来源线索：https://frida.re/docs/ios/ 、https://github.com/apple-oss-distributions/objc4 、https://github.com/apple-oss-distributions/xnu
