import json
import subprocess
import sys
import hashlib
import importlib.util
import tempfile
import unittest
from pathlib import Path


SCRIPT_PATH = Path(__file__).resolve().parents[1] / "scripts" / "review_case.py"
SPEC = importlib.util.spec_from_file_location("review_case", SCRIPT_PATH)
REVIEW_CASE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(REVIEW_CASE)


class ReviewCaseTests(unittest.TestCase):
    def write_case(self, root, include_report=True):
        evidence_dir = root / "evidence"
        report_dir = root / "report"
        evidence_dir.mkdir(parents=True)
        if include_report:
            report_dir.mkdir(parents=True)

        artifact = evidence_dir / "sample.bin"
        artifact.write_bytes(b"reverse-skill case review fixture")
        digest = hashlib.sha256(artifact.read_bytes()).hexdigest()

        (root / "scope.md").write_text(
            """# Case Scope

## auth
- status: granted
- basis: lab_only

## in_scope
- assets:
  - evidence/sample.bin

## network_profile
- mode: offline

## signoff
- ready_for_act: true
""",
            encoding="utf-8",
        )
        (root / "workitems.md").write_text(
            """# Work Items

| ID | title | role | targets | surface | status | evidence | notes |
|----|-------|------|---------|---------|--------|----------|-------|
| WI-001 | Recover sample behavior | cre | sample.bin | binary | done | E-001 | |
""",
            encoding="utf-8",
        )
        (root / "timeline.md").write_text(
            """# Timeline (append-only)

## 2026-08-02T00:00:00Z | cre | static
- action: inspect local sample
- evidence_ids: [E-001]
""",
            encoding="utf-8",
        )
        (evidence_dir / "E-001.md").write_text(
            """### E-001
- title: Sample hash
- severity: info
- status: observed
- content_hash: sha256:%s
- artifact_path: evidence/sample.bin
- linked_workitem: WI-001
- repro_command: sha256sum evidence/sample.bin
- raw_excerpt: |
    fixture
""" % digest,
            encoding="utf-8",
        )
        if include_report:
            (report_dir / "analysis.md").write_text(
                """### F-001
- title: Sample behavior recovered
- severity: info
- category: reverse_algo
- status: validated
- evidence_ids: [E-001]
- location: sample.bin:0x10
- impact: n/a
- confidence: high
- repro_steps: |
    1. Run the fixture command.
- remediation: n/a

### P-001
- title: Static recovery path
- path_type: callflow
- start: sample.bin
- goal: recovered behavior
- steps: |
    1. Hash the sample with E-001.
- residual_risks: n/a
""",
                encoding="utf-8",
            )

    def test_valid_case_passes_with_hash_verification(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.write_case(root)
            result = REVIEW_CASE.review_case(root, verify_hashes=True)
            self.assertEqual(result["status"], "PASS")
            self.assertEqual(result["summary"]["evidence"], 1)
            self.assertEqual(result["summary"]["findings"], 1)
            self.assertEqual(result["summary"]["paths"], 1)

    def test_unknown_report_evidence_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.write_case(root)
            report = root / "report" / "analysis.md"
            report.write_text(report.read_text(encoding="utf-8").replace("E-001", "E-999"), encoding="utf-8")
            result = REVIEW_CASE.review_case(root)
            self.assertEqual(result["status"], "FAIL")
            self.assertTrue(any(item["code"] == "reference.unknown_evidence" for item in result["issues"]))

    def test_hash_mismatch_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.write_case(root)
            (root / "evidence" / "sample.bin").write_bytes(b"changed fixture")
            result = REVIEW_CASE.review_case(root, verify_hashes=True)
            self.assertEqual(result["status"], "FAIL")
            self.assertTrue(any(item["code"] == "artifact.hash_mismatch" for item in result["issues"]))

    def test_markdown_output_contains_traceability_table(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.write_case(root)
            result = REVIEW_CASE.review_case(root)
            output = REVIEW_CASE.render_markdown(result)
            self.assertIn("## Traceability", output)
            self.assertIn("| E-001 | 1 | 1 | 2 |", output)

    def test_documented_offline_evidence_does_not_require_command(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.write_case(root)
            (root / "evidence" / "E-002.md").write_text(
                """### E-002
- title: Offline observation
- severity: info
- status: observed
- content_hash: n/a
- repro_command: n/a
- notes: offline-only observation
""",
                encoding="utf-8",
            )
            result = REVIEW_CASE.review_case(root)
            self.assertFalse(any(item["code"] == "evidence.repro_missing" for item in result["issues"]))

    def test_strict_mode_fails_when_report_is_missing(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.write_case(root, include_report=False)
            result = REVIEW_CASE.review_case(root, strict=True)
            self.assertEqual(result["status"], "FAIL")
            self.assertTrue(any(item["code"] == "report.missing" for item in result["issues"]))

    def test_completed_workitem_status_matches_current_case_convention(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.write_case(root)
            workitems = root / "workitems.md"
            workitems.write_text(
                workitems.read_text(encoding="utf-8").replace("| done |", "| completed |"),
                encoding="utf-8",
            )
            result = REVIEW_CASE.review_case(root)
            self.assertFalse(any(item["code"] == "workitem.status" for item in result["issues"]))

    def test_windows_drive_path_is_parsed_as_scope_asset(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.write_case(root)
            scope = root / "scope.md"
            scope.write_text(
                scope.read_text(encoding="utf-8")
                .replace("  - evidence/sample.bin", r"  - D:\reverse-skill")
                .replace("- mode: offline", "- mode: lab_only"),
                encoding="utf-8",
            )
            result = REVIEW_CASE.review_case(root)
            self.assertEqual(result["scope"]["assets"], [r"D:\reverse-skill"])
            self.assertFalse(any(item["code"] == "scope.assets_missing" for item in result["issues"]))
    def test_offline_domain_does_not_count_as_local_sample(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.write_case(root)
            scope = root / "scope.md"
            scope.write_text(
                scope.read_text(encoding="utf-8").replace("sample.bin", "sample.example.com"),
                encoding="utf-8",
            )
            result = REVIEW_CASE.review_case(root)
            self.assertTrue(any(item["code"] == "scope.offline_sample_missing" for item in result["issues"]))

    def test_crlf_duplicate_authoritative_scope_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.write_case(root)
            scope = root / "scope.md"
            text = scope.read_text(encoding="utf-8")
            text = text.replace("## network_profile\n- mode: offline", "## network_profile\n- mode: offline\n- mode: offline")
            text += "\n## auth\n- status: granted\n"
            scope.write_bytes(text.replace("\n", "\r\n").encode("utf-8-sig"))
            result = REVIEW_CASE.review_case(root)
            codes = {item["code"] for item in result["issues"]}
            self.assertIn("scope.section_duplicate", codes)
            self.assertIn("scope.field_duplicate", codes)


    def test_hash_verification_rejects_missing_artifact_path(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.write_case(root)
            evidence = root / "evidence" / "E-001.md"
            evidence.write_text(evidence.read_text(encoding="utf-8").replace(
                "- artifact_path: evidence/sample.bin\n", ""), encoding="utf-8")
            result = REVIEW_CASE.review_case(root, verify_hashes=True)
            self.assertEqual(result["status"], "FAIL")
            self.assertTrue(any(item["code"] == "artifact.path_missing" for item in result["issues"]))

    def test_hash_verification_rejects_outside_root_without_strict(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            root = base / "case"
            root.mkdir()
            self.write_case(root)
            outside = base / "outside.bin"
            outside.write_bytes(b"outside fixture")
            issues = []
            REVIEW_CASE.verify_artifact(root, "../outside.bin",
                hashlib.sha256(outside.read_bytes()).hexdigest(), issues, "E-001")
            self.assertEqual(issues[0]["code"], "artifact.outside_case")
            self.assertEqual(issues[0]["level"], "error")

    def test_hash_verification_rejects_symlink_escape(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            root = base / "case"
            root.mkdir()
            outside = base / "outside.bin"
            outside.write_bytes(b"outside fixture")
            link = root / "linked.bin"
            try:
                link.symlink_to(outside)
            except (OSError, NotImplementedError):
                self.skipTest("symlink creation unavailable on this host")
            issues = []
            REVIEW_CASE.verify_artifact(root, "linked.bin",
                hashlib.sha256(outside.read_bytes()).hexdigest(), issues, "E-001")
            self.assertEqual(issues[0]["code"], "artifact.outside_case")


    def test_file_artifact_cannot_skip_hash_verification_with_na(self):
        for strict in (False, True):
            with self.subTest(strict=strict), tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                self.write_case(root)
                evidence = root / "evidence" / "E-001.md"
                text = evidence.read_text(encoding="utf-8")
                digest = hashlib.sha256((root / "evidence" / "sample.bin").read_bytes()).hexdigest()
                evidence.write_text(text.replace("sha256:" + digest, "n/a"), encoding="utf-8")
                (root / "evidence" / "sample.bin").write_bytes(b"changed fixture")
                result = REVIEW_CASE.review_case(root, strict=strict, verify_hashes=True)
                self.assertEqual(result["status"], "FAIL")
                self.assertIn("artifact.hash_missing", {i["code"] for i in result["issues"]})

    def test_fileless_na_requires_reason_even_with_repro_command(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.write_case(root)
            evidence = root / "evidence" / "E-001.md"
            text = evidence.read_text(encoding="utf-8")
            digest = hashlib.sha256((root / "evidence" / "sample.bin").read_bytes()).hexdigest()
            text = text.replace("sha256:" + digest, "n/a").replace("- artifact_path: evidence/sample.bin\n", "")
            evidence.write_text(text, encoding="utf-8")
            result = REVIEW_CASE.review_case(root, strict=True, verify_hashes=True)
            self.assertEqual(result["status"], "FAIL")
            self.assertIn("evidence.hash_reason_missing", {i["code"] for i in result["issues"]})

    def test_fileless_manual_observation_with_reason_remains_valid(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.write_case(root)
            evidence = root / "evidence" / "E-001.md"
            digest = hashlib.sha256((root / "evidence" / "sample.bin").read_bytes()).hexdigest()
            text = evidence.read_text(encoding="utf-8").replace("sha256:" + digest, "n/a")
            text = text.replace("- artifact_path: evidence/sample.bin\n", "")
            text = text.replace("- repro_command: sha256sum evidence/sample.bin", "- repro_command: n/a\n- notes: offline manual observation; no file was produced")
            evidence.write_text(text, encoding="utf-8")
            result = REVIEW_CASE.review_case(root, strict=True, verify_hashes=True)
            self.assertEqual(result["status"], "PASS")
            self.assertIn("- content_hash: n/a", evidence.read_text(encoding="utf-8"))

    def test_duplicate_workitem_reports_both_lines_and_keeps_first(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.write_case(root)
            path = root / "workitems.md"
            original = path.read_text(encoding="utf-8")
            first = next(n for n, line in enumerate(original.splitlines(), 1) if line.startswith("| WI-001"))
            duplicate_line = len(original.splitlines()) + 1
            path.write_text(original + "| WI-001 | Different task | analyst | other | file | blocked | E-001 | duplicate |\n", encoding="utf-8")
            result = REVIEW_CASE.review_case(root, strict=True, verify_hashes=True)
            item = next(i for i in result["issues"] if i["code"] == "workitem.duplicate_id")
            self.assertEqual(result["status"], "FAIL")
            self.assertIn("first at workitems.md:" + str(first), item["message"])
            self.assertIn("repeated at workitems.md:" + str(duplicate_line), item["message"])
            records, _ = REVIEW_CASE.parse_workitems(root, [])
            self.assertEqual(records["WI-001"]["status"], "done")

    def check_duplicate_report_id(self, kind, record_id):
        for cross_file in (False, True):
            with self.subTest(cross_file=cross_file), tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                self.write_case(root)
                first_path = root / "report" / "analysis.md"
                original = first_path.read_text(encoding="utf-8")
                match = next(m for m in (REVIEW_CASE.FINDING_HEADING if kind == "finding" else REVIEW_CASE.PATH_HEADING).finditer(original))
                first_line = original.count("\n", 0, match.start()) + 1
                body = next(body for rid, body, _ in REVIEW_CASE.report_sections(original,
                    REVIEW_CASE.FINDING_HEADING if kind == "finding" else REVIEW_CASE.PATH_HEADING) if rid == record_id)
                if cross_file:
                    duplicate_path = root / "report" / "z-second.md"
                    duplicate_line = 1
                    duplicate_path.write_text(body, encoding="utf-8")
                else:
                    duplicate_path = first_path
                    duplicate_line = len(original.splitlines()) + 2
                    duplicate_path.write_text(original + "\n" + body, encoding="utf-8")
                result = REVIEW_CASE.review_case(root, strict=True, verify_hashes=True)
                item = next(i for i in result["issues"] if i["code"] == kind + ".duplicate_id")
                first_location = str(first_path.relative_to(root)) + ":" + str(first_line)
                duplicate_location = str(duplicate_path.relative_to(root)) + ":" + str(duplicate_line)
                self.assertEqual(result["status"], "FAIL")
                self.assertIn("first at " + first_location, item["message"])
                self.assertIn("repeated at " + duplicate_location, item["message"])
                self.assertEqual(item["path"], duplicate_location)

    def test_duplicate_finding_ids_rejected_with_both_locations(self):
        self.check_duplicate_report_id("finding", "F-001")

    def test_duplicate_path_ids_rejected_with_both_locations(self):
        self.check_duplicate_report_id("path", "P-001")

    def test_distinct_workitem_finding_and_path_ids_still_pass(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.write_case(root)
            path = root / "workitems.md"
            path.write_text(path.read_text(encoding="utf-8") + "| WI-002 | Another task | analyst | sample.bin | file | completed | E-001 | |\n", encoding="utf-8")
            report = root / "report" / "analysis.md"
            (root / "report" / "second.md").write_text(report.read_text(encoding="utf-8").replace("F-001", "F-002").replace("P-001", "P-002"), encoding="utf-8")
            result = REVIEW_CASE.review_case(root, strict=True, verify_hashes=True)
            self.assertEqual(result["status"], "PASS")
            self.assertEqual(result["summary"]["workitems"], 2)
            self.assertEqual(result["summary"]["findings"], 2)
            self.assertEqual(result["summary"]["paths"], 2)

    def test_domain_statuses_are_not_automatically_lifecycle_statuses(self):
        for kind in ("finding", "evidence"):
            for status in ("confirmed", "inconclusive", "not_tested"):
                with self.subTest(kind=kind, status=status), tempfile.TemporaryDirectory() as directory:
                    root = Path(directory)
                    self.write_case(root)
                    path = root / ("report/analysis.md" if kind == "finding" else "evidence/E-001.md")
                    text = path.read_text(encoding="utf-8").replace("- status: " + ("validated" if kind == "finding" else "observed"), "- status: " + status)
                    path.write_text(text, encoding="utf-8")
                    result = REVIEW_CASE.review_case(root, strict=True, verify_hashes=True)
                    self.assertIn(kind + ".status", {i["code"] for i in result["issues"]})
                    self.assertEqual(path.read_text(encoding="utf-8"), text)

    def test_confirmed_note_does_not_promote_candidate_or_supply_evidence(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.write_case(root)
            path = root / "report" / "analysis.md"
            text = path.read_text(encoding="utf-8").replace("- status: validated", "- status: candidate\n- notes: domain_status=confirmed; independent verification pending")
            path.write_text(text, encoding="utf-8")
            findings, _, _ = REVIEW_CASE.parse_reports(root, [])
            self.assertEqual(findings[0]["status"], "candidate")
            path.write_text(text.replace("- evidence_ids: [E-001]", "- evidence_ids: []"), encoding="utf-8")
            result = REVIEW_CASE.review_case(root, strict=True, verify_hashes=True)
            self.assertIn("finding.evidence_missing", {i["code"] for i in result["issues"]})

    def test_unresolved_domain_notes_remain_visible_and_fail_strict(self):
        for kind in ("finding", "evidence"):
            for status in ("inconclusive", "not_tested"):
                with self.subTest(kind=kind, status=status), tempfile.TemporaryDirectory() as directory:
                    root = Path(directory)
                    self.write_case(root)
                    path = root / ("report/analysis.md" if kind == "finding" else "evidence/E-001.md")
                    text = path.read_text(encoding="utf-8").replace("- status: " + ("validated" if kind == "finding" else "observed"),
                        "- status: candidate\n- notes: domain_status=" + status + "; required project logs unavailable")
                    path.write_text(text, encoding="utf-8")
                    ordinary = REVIEW_CASE.review_case(root, verify_hashes=True)
                    strict = REVIEW_CASE.review_case(root, strict=True, verify_hashes=True)
                    self.assertEqual(ordinary["status"], "WARN")
                    self.assertEqual(strict["status"], "FAIL")
                    item = next(i for i in strict["issues"] if i["code"] == kind + ".domain_unresolved")
                    self.assertIn("domain_status=" + status, item["message"])
                    self.assertEqual(path.read_text(encoding="utf-8"), text)

    def test_cli_json_exit_codes_remain_compatible(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.write_case(root)
            command = [sys.executable, "-B", str(SCRIPT_PATH), str(root), "--strict", "--verify-hashes", "--format", "json"]
            valid = subprocess.run(command, capture_output=True, text=True, timeout=10)
            self.assertEqual(valid.returncode, 0, valid.stderr)
            self.assertEqual(json.loads(valid.stdout)["status"], "PASS")
            path = root / "workitems.md"
            path.write_text(path.read_text(encoding="utf-8") + "| WI-001 | Duplicate | analyst | sample.bin | file | done | E-001 | |\n", encoding="utf-8")
            invalid = subprocess.run(command, capture_output=True, text=True, timeout=10)
            self.assertEqual(invalid.returncode, 1, invalid.stderr)
            self.assertEqual(json.loads(invalid.stdout)["status"], "FAIL")


if __name__ == "__main__":
    unittest.main()
