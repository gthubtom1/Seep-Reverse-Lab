# 包体到运行验证

CRX2/3 有签名头与 ZIP 载荷，先按版本和声明长度核边界再提取；禁止简单寻找第一个 PK 字节当权威。XPI 还需检查签名元数据与发行身份；解压不证明签名有效。

权限面关注 `<all_urls>`、debugger、webRequest、nativeMessaging、externally_connectable 与 web_accessible_resources；每项关联实际调用。广泛 host 权限是能力上界，不代表所有 URL 可访问或所有请求均发生。

动态仅使用一次性 profile、测试账号和受控页面。先观察正常动作，再用本地测试页面/替身发送允许与拒绝消息；按真实 sender/context 做校验，不从请求自报 role 推断权限。验证 worker 终止后重新唤醒、配置加载失败、重复消息和 DNR 命中。

加载调试器可能维持 worker 存活；含 DevTools 与不含 DevTools 两种条件分别记录。未知脚本不装入日常浏览器。交付时按上下文列证据与覆盖，防止只读资料的静态结论冒充动态验证。
