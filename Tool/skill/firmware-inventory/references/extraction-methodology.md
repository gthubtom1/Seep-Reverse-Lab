# 从镜像到文件系统

先固定原始 bytes 的 SHA-256，用 `file firmware.bin` 和已有 `binwalk firmware.bin` 生成候选偏移；保存工具版本。工具 v2/v3 参数与输出不同，先核本地 help。熵曲线单位由工具决定，不能套固定阈值断言加密。

## 有界提取

1. 对每个 magic 候选核头部结构、声明长度与校验；扫描命中可能是压缩体内部的偶然字节。
2. 已知物理起点和长度时切片，记录 `[start,end)` 与父镜像摘要；所有大小须在输入内。递归层层保留映射，不把子文件偏移直接当 flash 地址。
3. SquashFS 用已有 `unsquashfs -d rootfs rootfs.squashfs`；JFFS2 用 jefferson；UBI 先列 volume/几何信息再用 ubi_reader。NAND 必须明确 page/OOB/ECC/bad-block 参数，不能把 OOB 当文件内容。
4. 未知格式用已安装 unblob 或 binwalk 提取功能作第二视图，限制深度、单文件/总输出量。先检查目录穿越、绝对路径及 symlink 外指；不挂载不可信文件系统到宿主，不以 root 运行解包器。
5. 解不开时按 wrapper→压缩→文件系统→加密层逐项排除，记录错误偏移。高熵和扫描全空都不足以证明加密。

## 提取完整性

列 init/inittab/rcS、ELF 解释器与库、Web/CGI、更新程序、配置和分区挂载引用；坏块、缺 volume、未识别区域单列。文件存在不代表启动时可达。硬编码秘密仅在交付中遮盖内容并留定位。

来源线索：https://github.com/ReFirmLabs/binwalk 、https://github.com/onekey-sec/unblob 、https://github.com/onekey-sec/ubi_reader
