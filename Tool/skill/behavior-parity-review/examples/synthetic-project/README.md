# 合成交接夹具

本目录只有无害文本/JSON，用于 check_handoff.py 烟测，不含目标样本，不是真实 REA 或行为等价验收。

清单及物理目录均使用项目相对路径 case-fixture/demo；可直接以本目录作为项目根检查，也可完整复制到临时目录后检查：

```text
python <skill>/scripts/check_handoff.py <synthetic-project> case-fixture/demo/notes/handoff-manifest.json
```

预期 PASS 且 semantic_verification=not_performed。修改 evidence/observation.md 后必须 SHA 检查失败；不刷新清单掩盖失败。原项目路径/摘要按夹具原始字节保留。
