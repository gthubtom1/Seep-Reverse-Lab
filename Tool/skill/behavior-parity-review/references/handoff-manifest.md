# 可选 v1 交接清单检查

[check_handoff.py](../scripts/check_handoff.py) 为旧 reconstruction 的只读脚本原样迁入。只检查固定布局下引用完整性，不执行目标/repro/verifier，不调用 REA，不证明行为等价。普通重建无需采用该 schema。

```text
python scripts/check_handoff.py <project-root> work/demo/notes/handoff-manifest.json --format json
```

成功退出 0、清单失败退出 1、参数错误退出 2。输出 `assessment_scope=machine_check_only`、`semantic_verification=not_performed`。示例见 [合成夹具说明](../examples/synthetic-project/README.md)，它的 bundle/obligation 为合成数据，不是真实工具输出。

顶层恰为 manifest_version=1、case_root、context_refs、feature_refs、bundle_refs、requirements。context_refs 固定 scope/timeline/workitems；feature_refs 固定 specs/同一 feature 下 spec/plan/tasks。文件引用为 `{path,sha256}`，路径项目相对、不准 ..、盘符/URI/外指链接，SHA 为原始 bytes。

每项 requirement 恰含 fr_id、source_kind、evidence_refs、unknown_refs、obligation_ref。source_kind 为 observed/inferred/unknown/designed；Evidence 指向 case/evidence/E-id.md（heading、artifact_path/content_hash 配对）；obligation_ref 用 document_ref + 非根 RFC6901 pointer 指向有 ID/正整数版本的对象。unknown_refs 元素含 document_ref/pointer/critical，显式关键未知使检查失败。全部 FR 必须唯一映射。

重复 JSON 键、越界路径、SHA 失配、缺 FR/E/指针会失败。完整 SHA 的语义错引、旧版本材料、漏列 unknown 仍可能 PASS，需独立审查。清单是引用投影，不是授权或任务数据库，不添加 ready/passed 来冒充权威结果。
