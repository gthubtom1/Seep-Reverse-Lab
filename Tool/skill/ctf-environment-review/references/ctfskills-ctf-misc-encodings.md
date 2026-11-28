<!-- Legacy attribution: ljagiello/ctf-skills @ 20d182d9377f0467830f314bb0f843cae4dbf55e; legacy header states MIT. Modified: bounded explicit transforms only. -->
# 编码、字节序与媒体题节选

hex/base64/base32/URL/ROT13 是候选转换，不是自动执行步骤。检查字符集、长度、padding 与逆变换，保留原始 bytes，不能 errors=replace 后继续解密。每层给输入/输出摘要和大小限制，不自动多层解压。

UTF-16 乱码先检查端序/BOM；数值数组可在题目约束下解释 IEEE754 原始字节，分别核大小端。QR 拼块先核序号、格数和 tile 尺寸，输出图片仅是派生数据，识别结果仍需题目校验。

不迁入未知解释器执行、在线跳转链或自动安装解码包。来源：https://github.com/ljagiello/ctf-skills 。
