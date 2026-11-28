#!/usr/bin/env python3
"""Check default startup health without rejecting explicit per-tool exposure choices."""
import contextlib
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("probe_mcp", Path(__file__).with_name("probe-mcp.py"))
probe_mcp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(probe_mcp)


class PiAcceptanceTest(unittest.TestCase):
    def run_check(self, config, tools=None, policy=False):
        with tempfile.TemporaryDirectory() as scratch:
            target = Path(scratch) / "mcp.json"
            target.write_text(json.dumps({"mcpServers": {"seep": config}}), encoding="utf-8")
            with patch.object(probe_mcp, "probe", return_value=(["fixture_tool"] if tools is None else tools, "", [])) as handshake:
                output = io.StringIO()
                with contextlib.redirect_stdout(output):
                    status = probe_mcp.main((["--require-execution-policy"] if policy else []) + ["--config", str(target), "--only", "seep", "--require-eager", "--json"])
                self.last_report = json.loads(output.getvalue())
                return status, handshake.call_count

    def test_inactive_or_indirect_config_cannot_pass_installation(self):
        for config in [{}, {"lifecycle": "lazy", "exposure": "direct"},
                       {"lifecycle": "eager", "exposure": "hidden"},
                       {"lifecycle": "eager", "exposure": "direct", "enabled": False}]:
            with self.subTest(config=config):
                self.assertEqual(self.run_check(config), (1, 0))

    def test_eager_direct_config_requires_a_handshake(self):
        self.assertEqual(self.run_check({"lifecycle": "eager", "exposure": "direct"}), (0, 1))

    def test_explicit_tool_overrides_are_preserved_and_reported(self):
        for overrides in [{"*": "hidden"}, {"fixture_*": "deferred"}, {"fixture_tool": "codemode"}]:
            with self.subTest(overrides=overrides):
                self.assertEqual(self.run_check({"lifecycle": "eager", "exposure": "direct", "toolExposure": overrides}), (0, 1))
                self.assertIn('fixture_tool', self.last_report['servers']['seep']['warnings'][0])

    def test_exact_names_win_over_patterns_and_first_pattern_wins(self):
        config = {"lifecycle": "eager", "exposure": "direct",
                  "toolExposure": {"*": "hidden", "fixture_tool": "direct"}}
        self.assertEqual(self.run_check(config), (0, 1))
        self.assertEqual(probe_mcp.effective_exposure("fixture_tool", {
            "toolExposure": {"fixture_*": "direct", "*": "hidden"}}), "direct")
        self.assertEqual(probe_mcp.effective_exposure("fixture_tool", {
            "toolExposure": {"*": "hidden", "fixture_*": "direct"}}), "hidden")
        self.assertEqual(probe_mcp.effective_exposure("fixture_tool", {
            "exposure": "direct", "toolExposure": {"fixture_?ool": "hidden"}}), "direct")

    def test_long_task_policy_is_explicit_for_both_hosts(self):
        base = {"lifecycle": "eager", "exposure": "direct"}
        for extra in [{}, {"timeout": 2}, {"timeout": 120, "requestTimeoutMs": 3000}]:
            self.assertEqual(self.run_check({**base, **extra}, policy=True), (1, 0))
        self.assertEqual(self.run_check({**base, "timeout": 120}, policy=True), (0, 1))

    def test_empty_tool_list_does_not_pass_core_acceptance(self):
        self.assertEqual(self.run_check({"lifecycle": "eager", "exposure": "direct"}, tools=[]), (1, 1))


if __name__ == "__main__":
    unittest.main()
