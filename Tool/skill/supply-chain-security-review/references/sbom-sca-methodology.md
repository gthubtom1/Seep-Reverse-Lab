# SBOM、SCA 与可达性

CycloneDX/SPDX JSON 先核文档版本、组件标识/版本/purl、依赖关系、hash 和许可证表达式；缺值单列。锁文件、安装依赖和最终制品不同，必须确定扫描对象。

本地目录可用已安装 Syft 生成 SBOM；本地 Trivy/OSV 扫描还需固定漏洞库与版本。缺库保持 DEGRADED，不联网补齐。CVE 命中需核受影响版本、配置、可达代码和防护条件；“没有看到调用”不等于不可达。

升级后比较组件图、新制品摘要、功能回归和签名信任。许可证兼容性需独立核，不依据包名或 SBOM 缺项推定许可。来源：https://cyclonedx.org/specification/overview/ ，https://spdx.dev/ ，https://osv.dev/ 。
