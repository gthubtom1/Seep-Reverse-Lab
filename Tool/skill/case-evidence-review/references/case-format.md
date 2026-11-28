# 本地案件字段契约

这是校验器支持的最小结构；案件写入用户指定项目目录，本技能目录只保存代码与格式。

## scope.md

```markdown
# Scope
## auth
- status: granted
- basis: existing_user_authorization_reference
## in_scope
- assets:
  - evidence/sample.bin
## network_profile
- mode: offline
## signoff
- ready_for_act: true
```

示例值只演示格式，必须从真实范围记录填入。offline 需要实际可读本地文件；在线可用 lab_only / authorized_target_only / unrestricted_lab，但这些标签不扩大会话授权。auth.status 为 granted/pending/denied；ready_for_act 为 true/false。

## workitems.md

```markdown
| ID | title | role | targets | surface | status | evidence | notes |
|---|---|---|---|---|---|---|---|
| WI-001 | Inspect fixture | analyst | sample.bin | file | done | E-001 | synthetic example |
```

支持 pending/in_progress/blocked/done/completed/cancelled。第六列状态、第七列证据不可调换。WI ID 在表内必须唯一；重复时拒绝并定位首次及重复行，保留首次记录，不静默覆盖。

## timeline.md

```markdown
# Timeline
## 2026-01-01T00:00:00Z | analyst | static
- action: hash the provided copy
- evidence_ids: [E-001]
```

时间为示例，实际条目追加记录，不替换旧记录。

## evidence/E-001.md

```markdown
### E-001
- title: Provided copy digest
- severity: info
- status: observed
- content_hash: sha256:<actual_64_hex_digest>
- artifact_path: evidence/sample.bin
- linked_workitem: WI-001
- repro_command: python /absolute/path/to/hash_manifest.py evidence/sample.bin
- raw_excerpt: |
    actual observed output
```

severity 支持 critical/high/medium/low/info/n/a/n/a_re；status 支持 observed/candidate/validated/false_positive/accepted_risk/superseded。无文件的人工观察可 `content_hash: n/a`，但必须在已有 `notes` 中说明为什么没有文件摘要；不生成占位或伪造 hash。命令 n/a 时 notes 还必须解释 offline/离线/not applicable 限制。

使用 `--verify-hashes` 时，只要 `artifact_path` 有值，就必须提供合法 SHA-256；`n/a` 会报错，严格模式不能通过。合法摘要缺路径、路径越界或摘要不匹配也报错；解析符号链接后越出案件根同样拒绝。

## report/analysis.md

```markdown
### F-001
- title: Supported conclusion
- severity: info
- status: validated
- evidence_ids: [E-001]
- confidence: high
- location: fixture
- impact: limited to the provided evidence
- remediation: next action
### P-001
- title: Offline validation path
- path_type: callflow
- steps: |
    1. Hash provided copy (E-001).
```

Path 类型 attack/callflow/solve。F ID、P ID 分别在整个 `report/` 内唯一，同文件或跨文件重复均报错，给出首次和重复文件/行号；历史更正使用不同 ID 并说明取代关系，不能用同 ID 覆盖。

## 领域结论与记录生命周期的交接

领域结论 `confirmed / candidate / inconclusive / not_tested` 与 Evidence/Finding 的 `status` 含义不同。校验器不自动转换，也不接受把领域词汇直接填入生命周期 `status`。使用已有 `notes` 保留原结论及适用范围：

| 原领域结论 | Evidence/Finding 记录方式 |
|---|---|
| confirmed | 原始证据按实际采集状态记录；Finding 在独立复核前保留 candidate。只有真实证据、复现和人工技术复核支持结论时才可写 validated。notes 保留 `domain_status=confirmed` 及复核依据或待核限制。 |
| candidate | 对候选主张使用 candidate，notes 保留 `domain_status=candidate` 及缺失证据；既有真实观察不因该结论而变更状态。 |
| inconclusive | 尚无定论的主张使用 candidate，notes 保留 `domain_status=inconclusive`、矛盾/缺件与复验条件，不改成 observed 或 validated。 |
| not_tested | 待测试主张使用 candidate，notes 保留 `domain_status=not_tested`、未执行原因与所需项目输入，不编造观察或测试产物。 |

例如一个有真实配置证据、但缺少运行日志的 Finding 可保留：

```markdown
- status: candidate
- notes: domain_status=inconclusive; limitation=runtime logs unavailable; recheck after project log export
```

含 `domain_status=inconclusive` 或 `domain_status=not_tested` 的 notes 会产生未解决警告：普通模式 WARN、严格模式 FAIL。原状态和限制留在输入记录内，校验器不改写它们。没有真实可引用证据时，在既有工作项/notes 中保留阻塞与限制，不能伪造 E/F 记录来满足交接。

字段解析仅为常见 Markdown 契约，不执行命令、不验证法律授权或技术事实。严格模式把警告当失败；无 report 的资料包应如实报告未达完整交接要求。结构 PASS 也不代表所有 candidate 已完成技术验证。
