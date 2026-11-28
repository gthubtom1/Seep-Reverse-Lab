# 运行时观察与最小插桩

先记录 Frida 客户端/server/Gadget 版本、ABI、设备和应用摘要，检查进程/类加载状态。Frida 17 的独立编译 agent 可能需要显式 Java/ObjC bridge，不能把旧示例当所有宿主通用脚本。

## Java 与 native

Java 先枚举准确 overload，再用 `Java.perform` 在类加载完成后安装观察。用保存的 overload 的 `.call(this, ...)` 调原方法，保留异常和返回；不要递归调用 replacement。限定日志长度并遮盖测试账号秘密。

Native 以导出或已验证的模块 RVA 定位，记录加载基址、指令集（含 ARM Thumb）和函数原型。当前 API 可用 `Process.getModuleByName("libc.so").getExportByName("open")`；`Interceptor.attach` 中 onEnter 保存 `this.path`，onLeave 读保存值。指针先查空、页范围和长度；未知指针不直接 hexdump。

ObjC 用 `ObjC.available` 与准确 selector 获取 implementation，args[0]/args[1] 是 self/selector；在 onEnter 取参数，onLeave 不引用未保存的 args。确认实际派发到父类还是元类。

## 观察、实验修改与复测

1. 首轮只观察，固定一次业务动作及输入输出。
2. 若 pinning 或测试环境检查阻断，在应用内定位具体检查点；测试副本上只改该点并记录前后值。证书信任和 pinning 分开验证。
3. 重签/Gadget 会改变签名、完整性与权限；保留原包、变更清单和测试签名。恢复未修改包验证正常业务。
4. Objection 命令随版本变化，先看本地 help；不能因历史 `android sslpinning disable` 存在就断言已覆盖所有 native 网络栈。

交付：应用/模块摘要、函数/overload、RVA、采样时机、原始向量、改动与回滚。缺设备可完成静态映射，动态覆盖记 DEGRADED。

来源线索：https://frida.re/docs/javascript-api/ 、https://frida.re/docs/ios/ 、https://github.com/sensepost/objection
