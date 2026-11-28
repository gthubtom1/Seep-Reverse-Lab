# 本地题包解码与分类示例

运行目录约定：以下 `scripts/`、`examples/` 相对本技能根目录；实际案件/题包/输出使用用户项目的明确路径。仅执行当前任务需要且前提已满足的命令，文档示例不自动运行。

```bash
python scripts/decode_layers.py --operation hex --text 666c61677b64656d6f7d
python scripts/decode_layers.py --operation base64 --text ZmxhZ3tkZW1vfQ==
python scripts/decode_layers.py --operation rot13 --text synt{qrzb}
```

输出包含输入/输出 SHA256、长度和 hex 表示；示例输出 `flag{demo}` 只是合成 fixture。默认只做指定的一层，不自动循环解压/执行/联网；每层由题目证据选择操作，保留配方。base64 和 hex 重叠时比较格式与逆变换，不能单凭字符集断定编码。

古典密码分支：先核字母表/标点保持、重复周期与已知题面前缀；Caesar 只需 26 候选，Vigenere 的周期统计需要足够文本。异或已知文件头只能约束相应位置的密钥，不将“可读几个字节”当完整解密。

PCAP 分支：[帧/会话取证](seep-offline-pcap-evidence.md)；镜像分支：[偏移与派生](seep-offline-image-and-transform-evidence.md)。需要执行题目时交给已经批准的隔离环境；Docker/rootless 并不提供独立内核，不能把本机直接当安全沙箱。

终点验收为：同一附件摘要+同一配方可重复得到候选+题目约束/已提供校验器确认。缺远程服务只报告本地候选和未完成验证，不自动连接竞赛平台。

原版 MCP 的实际函数、参数和覆盖限制见 [工具衔接](../../assessment-tooling-review/references/tool-adapters.md)。仅使用当前宿主已注册且 schema 一致的能力。
