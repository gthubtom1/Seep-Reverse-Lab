<!-- Legacy attribution: ljagiello/ctf-skills @ 20d182d9377f0467830f314bb0f843cae4dbf55e; legacy header states MIT. Modified: offline classic-cipher subset. -->
# 本地古典密码题方法节选

Caesar 枚举 26 个位移，Atbash 用字母镜像映射；先限定 ASCII 字母表，不能对所有 Unicode isalpha 机械减 A。Vigenere 根据重复片段距离和足够长度的频率推测周期，再按已知题面约束验证，不将一个 GCD 直接视为真密钥长。

重复 XOR 给定已知文件头时，按各位置模密钥长恢复候选，结合其他结构/尾标记验证。短可读片段不能证明全文件正确。所有候选在本地处理，保留操作、偏移和输入/输出摘要，不上传在线求解器。

来源：https://github.com/ljagiello/ctf-skills 。
