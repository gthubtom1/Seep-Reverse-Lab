# 最小补环境

在原环境记录属性路径、访问位置、描述符、原型、类型、异常与调用顺序。只实现观测到的宿主契约。时间和随机数可在实验中固定，但必须注明人为值，保留未经修改的基线。

每个补丁记 `missing dependency → observed contract → local implementation → vector → first divergence`。Proxy get trap 须满足不可配置属性的不变量；空函数不能替代具内部槽的 DOM/Crypto 对象。出现新分歧就撤回或隔离补丁，返回采样。

签名向量保存序列化前结构、编码后 hex/长度、哈希前字节和输出。JSON 排序只有在协议证据支持时采用；URLSearchParams 的加号/空格、重复键和 Unicode 码元边界须单独检查。
