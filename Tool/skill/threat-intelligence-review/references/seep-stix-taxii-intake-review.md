---
name: seep-stix-taxii-intake-review
description: 离线校验 STIX 结构与指标，复核既有 TAXII 导出和分享边界。
scope: 情报元数据和离线交换数据审阅
sources:
  - "https://github.com/oasis-open/cti-documentation/blob/main/stix/gettingstarted.md"
  - "https://github.com/oasis-open/cti-documentation/blob/main/examples/example_json/malware-indicator-for-file-hash.json"
  - "https://github.com/oasis-open/cti-documentation/blob/main/taxii/intro.md"
---

# STIX / TAXII：交换数据入库前校验

**先分载荷和传输。** STIX 2.1 定义对象和关系；TAXII 2.1 定义通过 HTTPS 交换的 API。离线输入是经过批准的 JSON/导出元数据，不解析为可执行对象，不访问指标指向的位置，也不获取样本。对既有 TAXII 记录核对 API Root、Collection、媒体类型、导出范围和分页完整性；TAXII 2.1 未定义 Channel 服务。

1. **结构与语义两关。** 核对对象 `type`、`spec_version`、ID、时间、引用、标记和适用的版本字段；按对象类型处理去重及更新，不用 ID 去重后覆盖所有历史。JSON 结构通过后再检查 STIX 约束及指标 pattern；结构正确不代表情报真实。
2. **辨别指标与观测。** OASIS 哈希示例把 `indicator`、`malware` 与 `indicates` 关系分开。判断时记录哈希算法、来源、适用时间、有效期与置信依据，区分「外部声称」「本地观察到」「分析判断」。过期或撤销项保留审计记录并从活跃匹配集移出。
3. **按分享范围落库。** 只把适用且有权限处理的数据纳入；受限内容和身份信息按标记隔离，引用无法解析时记录缺口，不补造关系。审查通过的指标进入人工分诊清单，不直接触发自动处置。

**失败信号**：将 TAXII Envelope 当作 STIX Bundle、分页不全、同 ID 版本被覆盖、指标语法通过但来源/标记未知。保留原始导出哈希、校验报告和处置状态。

来源：[OASIS STIX 2.1 入门](https://github.com/oasis-open/cti-documentation/blob/main/stix/gettingstarted.md) · [OASIS 哈希指标结构示例](https://github.com/oasis-open/cti-documentation/blob/main/examples/example_json/malware-indicator-for-file-hash.json) · [OASIS TAXII 说明](https://github.com/oasis-open/cti-documentation/blob/main/taxii/intro.md)
