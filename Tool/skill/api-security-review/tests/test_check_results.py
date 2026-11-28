"""Offline synthetic CLI regressions; no API requests or target execution."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "check_results.py"


class CheckResultsTests(unittest.TestCase):
    def row(self, name="own-read", expected="allow", actual="allow", state_ok=True):
        return {"id": name, "expected": expected, "actual": actual,
                "state_ok": state_ok, "evidence": "synthetic:" + name}

    def run_results(self, data):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "results.json"
            path.write_text(json.dumps(data), encoding="utf-8")
            result = subprocess.run([sys.executable, "-B", str(SCRIPT), str(path)],
                                    capture_output=True, text=True, timeout=10)
            self.assertEqual(result.stderr, "")
            output = json.loads(result.stdout)
            self.assertIs(output["coverage_checked"], False)
            self.assertIn("planned matrix", output["coverage_note"])
            return result.returncode, output

    def test_existing_example_passes_without_claiming_complete_coverage(self):
        data = json.loads((ROOT / "examples" / "authorization-results.json").read_text(encoding="utf-8"))
        code, output = self.run_results(data)
        self.assertEqual(code, 0)
        self.assertEqual((output["total"], output["passed"], output["failed"]), (2, 2, []))

    def test_single_deny_is_only_a_record_comparison(self):
        code, output = self.run_results([self.row("cross-tenant", "deny", "deny")])
        self.assertEqual(code, 0)
        self.assertEqual((output["total"], output["passed"], output["failed"]), (1, 1, []))
        self.assertIn("missing allow/deny controls", output["coverage_note"])

    def test_mismatched_decision_still_fails(self):
        code, output = self.run_results([self.row("cross-tenant", "deny", "allow")])
        self.assertEqual(code, 1)
        self.assertEqual(output["failed"], ["cross-tenant"])
        self.assertEqual(output["passed"], 0)

    def test_state_change_on_deny_still_fails(self):
        code, output = self.run_results([self.row("cross-tenant", "deny", "deny", False)])
        self.assertEqual(code, 1)
        self.assertEqual(output["failed"], ["cross-tenant"])

    def test_duplicate_ids_still_rejected(self):
        code, output = self.run_results([self.row(), self.row()])
        self.assertEqual(code, 2)
        self.assertIn("duplicate id", output["error"])

    def test_empty_input_still_rejected(self):
        code, output = self.run_results([])
        self.assertEqual(code, 2)
        self.assertIn("nonempty", output["error"])

    def test_missing_state_evidence_still_rejected(self):
        row = self.row()
        del row["state_ok"]
        code, output = self.run_results([row])
        self.assertEqual(code, 2)
        self.assertIn("state_ok boolean", output["error"])


if __name__ == "__main__":
    unittest.main()
