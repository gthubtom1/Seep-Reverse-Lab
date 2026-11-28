#!/usr/bin/env python3
"""Failed, missing, or management-only calls must not pass task evidence checks."""
import contextlib
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest

spec = importlib.util.spec_from_file_location("session_audit", Path(__file__).with_name("audit-lab-session.py"))
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class EvidenceTest(unittest.TestCase):
    def check_calls(self, specs):
        rows = []
        for index, (name, args, outcome) in enumerate(specs):
            call_id = str(index)
            rows.append({"type": "message", "message": {"role": "assistant", "content": [
                {"type": "toolCall", "id": call_id, "name": name, "arguments": args}]}})
            if outcome is not None:
                rows.append({"type": "message", "message": {"role": "toolResult", "toolCallId": call_id,
                    "toolName": name, "isError": outcome, "content": []}})
        with tempfile.TemporaryDirectory() as scratch:
            path = Path(scratch) / "session.jsonl"
            path.write_text("\n".join(json.dumps(row) for row in rows), encoding="utf-8")
            report = module.audit(path)
            with contextlib.redirect_stdout(io.StringIO()):
                status = module.main([str(path), "--require-skill", "--require-mcp"])
            return report, status

    def test_successful_skill_and_business_call(self):
        report, status = self.check_calls([("read", {"path": "C:/agent/skills/example/SKILL.md"}, False),
                                            ("mcp__seep__list_tools", {}, False)])
        self.assertEqual(status, 0)
        self.assertEqual(len(report["successful_skill_reads"]), 1)
        report, status = self.check_calls([("read", {"path": "SKILL.md"}, False),
                                          ("mcp_seep_seep_status", {}, False)])
        self.assertEqual(status, 0)
        self.assertEqual(report["successful_seep_calls"], ["mcp_seep_seep_status"])

    def test_management_does_not_count_as_business_execution(self):
        report, status = self.check_calls([("mcp_status", {}, False), ("mcp_connect", {}, False)])
        self.assertEqual(status, 1)
        self.assertEqual(report["successful_seep_calls"], [])

    def test_failed_and_pending_calls_do_not_count(self):
        report, status = self.check_calls([("read", {"path": "SKILL.md"}, True), ("seep_r2", {}, None)])
        self.assertEqual(status, 1)
        self.assertEqual(report["successful_skill_reads"], [])
        self.assertEqual(report["failed_calls"], ["read"])
        self.assertEqual(report["pending_calls"], ["seep_r2"])

    def test_rewound_branches_do_not_supply_execution_evidence(self):
        rows = [
            {"type": "message", "id": "root", "parentId": None, "message": {"role": "user", "content": []}},
            {"type": "message", "id": "old-call", "parentId": "root", "message": {"role": "assistant", "content": [
                {"type": "toolCall", "id": "call", "name": "seep_status", "arguments": {}}]}},
            {"type": "message", "id": "old-result", "parentId": "old-call", "message": {
                "role": "toolResult", "toolCallId": "call", "isError": False}},
            {"type": "message", "id": "new-branch", "parentId": "root", "message": {"role": "user", "content": []}},
        ]
        with tempfile.TemporaryDirectory() as scratch:
            path = Path(scratch) / "branched.jsonl"
            path.write_text("\n".join(json.dumps(row) for row in rows), encoding="utf8")
            self.assertEqual(module.audit(path)["successful_seep_calls"], [])
            rows[-1]["parentId"] = "old-result"
            path.write_text("\n".join(json.dumps(row) for row in rows), encoding="utf8")
            self.assertEqual(module.audit(path)["successful_seep_calls"], ["seep_status"])

    def test_bash_reads_require_manual_review(self):
        report, status = self.check_calls([("bash", {"command": "cat 'C:/agent/skills/example/SKILL.md'"}, False)])
        self.assertEqual(status, 1)
        self.assertEqual(report["bash_skill_read_candidates"], ["0"])


if __name__ == "__main__":
    unittest.main()
