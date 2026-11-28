---
name: seep-offline-image-and-transform-evidence
description: 在离线镜像和派生数据之间保留偏移、时间、配方及完整性证据。
scope: 镜像离线枚举与只读数据转换
sources:
  - "https://www.sleuthkit.org/sleuthkit/man/fls.html"
  - "https://github.com/gchq/CyberChef/blob/master/README.md"
---

# 镜像枚举与离线转换记录

1. **保护原件。** 记录每个镜像分片或附件的长度和 SHA-256；只读副本在隔离区处理，不挂成可写盘、不运行其中的文件。记录镜像类型、分区偏移和扇区大小；`fls` 的 `-o` 是扇区偏移而非字节数，必要时用 `-b` 固定设备扇区字节数。
2. **先列目录，后解释时间。** 用 `fls` 记录路径、元数据地址、时间字段和删除标记；用 `-m` 输出时间线输入时记下挂载点前缀、时区和校时依据。递归不会进入已删除目录；目录项存在不代表内容仍完整，元数据时间也不自动等同用户操作时间。
3. **转换另存。** 在批准的离线 CyberChef 中仅做所需的十六进制、字符编码等数据转换；保存不含输入的配方、版本、输入字节范围、输出摘要及哈希。禁止用嵌有输入的分享链接归档；可读文本只是派生数据，用独立字节视图复核。

**失败信号**：分片缺失、分区/偏移对不上、输出时区未记录、解码出现替换字符或输出无法重复。回到原始偏移和配方复核；镜像不可读或权限不足写为证据缺口。

来源：[The Sleuth Kit fls 手册](https://www.sleuthkit.org/sleuthkit/man/fls.html) · [GCHQ CyberChef 项目文档](https://github.com/gchq/CyberChef/blob/master/README.md)
