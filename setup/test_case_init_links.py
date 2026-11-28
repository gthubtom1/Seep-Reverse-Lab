"""Local template regression: temporary cases only; no router hint or target execution.

Run: python -X utf8 -B -m unittest discover -s setup -p test_case_init_links.py -v
"""
import hashlib
import importlib.util
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "Tool" / "skill"
INIT = ROOT / "Tool" / "scripts" / "case-init.ps1"
INDEX = ROOT / "Tool" / "mcp" / "Tool" / "reverselab" / "kb" / "field_journal__index.md"
REVIEW_PATH = SKILLS / "case-evidence-review" / "scripts" / "review_case.py"
SPEC = importlib.util.spec_from_file_location("case_init_review", REVIEW_PATH)
REVIEW = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(REVIEW)
HOSTS = list(dict.fromkeys(
    path for name in ("powershell", "pwsh") if (path := shutil.which(name))
))


class CaseInitLinksTests(unittest.TestCase):
    def test_powershell_source_keeps_bom_and_crlf(self):
        data = INIT.read_bytes()
        self.assertTrue(data.startswith(b"\xef\xbb\xbf"))
        self.assertGreater(data.count(b"\r\n"), 0)
        self.assertNotIn(b"\n", data.replace(b"\r\n", b""))
        self.assertNotIn(b"\r", data.replace(b"\r\n", b""))

    def test_template_skill_references_resolve(self):
        source = INIT.read_text(encoding="utf-8-sig")
        templates = source[source.index('$scope = @"'):]
        for removed in ("skills/ops/", "append-evidence.ps1", "docs-generator", "field-journal"):
            self.assertNotIn(removed, templates)
        self.assertIn("- field_journal: true", templates)
        self.assertIn("notes/field_journal.md", templates)
        refs = re.findall(r"skills/([A-Za-z0-9_./-]+\.(?:md|py))", templates)
        self.assertTrue(refs)
        for ref in refs:
            with self.subTest(ref=ref):
                self.assertTrue((SKILLS / ref).is_file(), ref)

    def test_all_47_journal_links_resolve(self):
        refs = re.findall(r"\]\((\./[^)]+)\)", INDEX.read_text(encoding="utf-8"))
        self.assertEqual(len(refs), 47)
        self.assertEqual(len(set(refs)), 38)
        for ref in refs:
            with self.subTest(ref=ref):
                self.assertTrue(ref.startswith("./field_journal_"))
                self.assertTrue((INDEX.parent / unquote(ref)).is_file(), ref)

    def test_reconstruction_and_diff_local_links_resolve(self):
        seen = set()
        for name in ("behavior-parity-review", "binary-version-diff"):
            for path in (SKILLS / name).rglob("*.md"):
                for ref in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8-sig")):
                    if re.match(r"[A-Za-z][A-Za-z0-9+.-]*:|#", ref):
                        continue
                    target = (path.parent / unquote(ref.split("#", 1)[0])).resolve()
                    with self.subTest(path=path.relative_to(ROOT), ref=ref):
                        self.assertTrue(target.exists(), ref)
                    seen.add(target)
        self.assertIn(INDEX.resolve(), seen)
        self.assertIn((SKILLS / "browser-workflow-qa" / "SKILL.md").resolve(), seen)
        self.assertIn((SKILLS / "softseep" / "references" / "ui-verification.md").resolve(), seen)
        self.assertIn((SKILLS / "behavior-parity-review" / "references" / "upstream-follow-update.md").resolve(), seen)

    def initialize(self, host, project, name, *args):
        result = subprocess.run(
            [host, "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass",
             "-File", str(INIT), "-ProjectRoot", str(project), "-CaseName", name, *args],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=30,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        case = project / "work" / name
        self.assertEqual({p.name for p in case.iterdir()},
                         {"evidence", "notes", "report", "scope.md", "timeline.md", "workitems.md", "README.md"})
        self.assertIn(b"CASE ->", result.stdout)
        self.assertIn(b"PRIMARY skill:", result.stdout)
        self.assertIn(b"NEXT:", result.stdout)
        for path in (case / "scope.md", case / "timeline.md", case / "workitems.md", case / "README.md"):
            self.assertTrue(path.read_bytes().startswith(b"\xef\xbb\xbf"))
        return case

    @unittest.skipUnless(HOSTS, "PowerShell host unavailable")
    def test_generated_scope_preserves_auth_network_and_readiness(self):
        for host in HOSTS:
            with self.subTest(host=host), tempfile.TemporaryDirectory(prefix="seep-case-links-") as directory:
                project = Path(directory) / "project with spaces"
                project.mkdir()
                sample = project / "synthetic.txt"
                sample.write_bytes(b"local inert fixture; never executed")
                sentinel = project / "work" / "existing-case" / "notes" / "user.txt"
                sentinel.parent.mkdir(parents=True)
                sentinel.write_bytes(b"existing user data")
                scenarios = [
                    ("pending", [], "pending", "offline", "false", {"scope.offline_sample_missing", "scope.not_ready"}),
                    ("forced-pending", ["-ReadyForAct", "-Sample", str(sample)], "pending", "offline", "false", {"scope.not_ready"}),
                    ("ready-sample", ["-Preset", "offline-sample", "-Sample", str(sample)], "granted", "offline", "true", set()),
                    ("denied", ["-AuthGranted", "-AuthStatus", "denied", "-ReadyForAct", "-Sample", str(sample)], "denied", "offline", "false", {"scope.not_ready"}),
                    ("offline-url", ["-AuthGranted", "-ReadyForAct", "-TargetUrl", "https://fixture.invalid/", "-NetworkProfile", "offline"], "granted", "offline", "false", {"scope.offline_sample_missing", "scope.not_ready"}),
                    ("network", ["-AuthGranted", "-TargetUrl", "https://fixture.invalid/", "-NetworkProfile", "authorized"], "granted", "authorized_target_only", "true", set()),
                ]
                for name, args, auth, network, ready, scope_codes in scenarios:
                    with self.subTest(scenario=name):
                        case = self.initialize(host, project, name, *args)
                        result = REVIEW.review_case(case, verify_hashes=True)
                        self.assertEqual(result["scope"]["auth_status"], auth)
                        self.assertEqual(result["scope"]["network_mode"], network)
                        self.assertEqual(result["scope"]["ready_for_act"], ready)
                        self.assertEqual({x["code"] for x in result["issues"]},
                                         scope_codes | {"evidence.empty", "report.missing"})
                        strict = REVIEW.review_case(case, strict=True, verify_hashes=True)
                        self.assertEqual(strict["status"], "FAIL")  # No invented evidence/report to make init green.
                self.assertEqual(sentinel.read_bytes(), b"existing user data")
                self.assertEqual(sample.read_bytes(), b"local inert fixture; never executed")

    @unittest.skipUnless(HOSTS, "PowerShell host unavailable")
    def test_generated_case_accepts_current_manual_record_fields_and_detects_tampering(self):
        # Use the existing field contract as the manual-record template, not a new schema.
        contract = (SKILLS / "case-evidence-review" / "references" / "case-format.md").read_text(encoding="utf-8")
        blocks = re.findall(r"```markdown\n(.*?)```", contract, re.DOTALL)
        evidence_template = next(block for block in blocks if block.startswith("### E-001"))
        report_template = next(block for block in blocks if block.startswith("### F-001"))
        for host in HOSTS:
            with self.subTest(host=host), tempfile.TemporaryDirectory(prefix="seep-case-records-") as directory:
                project = Path(directory)
                sample = project / "inert-fixture.bin"
                sample.write_bytes(b"synthetic offline fixture")
                case = self.initialize(host, project, "records", "-Preset", "offline-sample", "-Sample", str(sample))
                artifact = case / "evidence" / "sample.bin"
                artifact.write_bytes(sample.read_bytes())
                digest = hashlib.sha256(artifact.read_bytes()).hexdigest()
                evidence = evidence_template.replace("<actual_64_hex_digest>", digest).replace(
                    "- repro_command: python /absolute/path/to/hash_manifest.py evidence/sample.bin",
                    "- repro_command: n/a\n- notes: offline synthetic fixture; digest computed by this regression test",
                ).replace("actual observed output", digest)
                (case / "evidence" / "E-001.md").write_text(evidence, encoding="utf-8")
                report_path = case / "report" / "analysis.md"
                report_path.write_text(report_template, encoding="utf-8")
                workitems = case / "workitems.md"
                workitems.write_text(workitems.read_text(encoding="utf-8-sig").replace(
                    "| in_progress | | |", "| in_progress | E-001 | synthetic fixture |"), encoding="utf-8-sig")
                with (case / "timeline.md").open("a", encoding="utf-8") as output:
                    output.write("\n## 2026-01-01T00:00:00Z | analyst | static\n- action: hash synthetic fixture\n- evidence_ids: [E-001]\n")
                result = REVIEW.review_case(case, strict=True, verify_hashes=True)
                self.assertEqual(result["status"], "PASS", result["issues"])
                self.assertEqual(result["traceability"]["E-001"], {"workitems": 1, "timeline": 1, "reports": 2})
                artifact.write_bytes(b"tampered synthetic fixture")
                bad_hash = REVIEW.review_case(case, strict=True, verify_hashes=True)
                self.assertIn("artifact.hash_mismatch", {x["code"] for x in bad_hash["issues"]})
                report_path.write_text(report_template.replace("E-001", "E-999"), encoding="utf-8")
                bad_ref = REVIEW.review_case(case, strict=True)
                self.assertIn("reference.unknown_evidence", {x["code"] for x in bad_ref["issues"]})


if __name__ == "__main__":
    unittest.main()
