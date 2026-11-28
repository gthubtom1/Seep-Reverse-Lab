#!/usr/bin/env python3
"""Isolated local-tools regression tests; no real inventory or tool is used.

Run: python setup/test_local_tools.py
Every available PowerShell host runs the same suite. Missing hosts are skipped;
a host that is found but fails to run is a failure, not a skip.
"""
from __future__ import annotations

import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "Tool/skill/local-tools/scripts/tool-index.ps1"
WRAPPER = ROOT / "Tool/scripts/tool-index.ps1"


class LocalToolsTests(unittest.TestCase):
    shell: str

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="seep-local-tools-")
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.agent = self.base / "isolated-profile"
        self.inventory = self.agent / "tools.json"
        self.env = os.environ.copy()
        # Both must point to the same temp path, even if the invoking user has
        # either variable set to a real deployment.
        self.env.update(SEEP_AGENT_DIR=str(self.agent), PI_CODING_AGENT_DIR=str(self.agent))
        self.marker = self.base / "must-not-execute.txt"

    def run_ps(self, *args, wrapper=False, success=True):
        proc = subprocess.run(
            [self.shell, "-NoLogo", "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass",
             "-File", str(WRAPPER if wrapper else SCRIPT), *map(str, args)],
            env=self.env, cwd=self.base, stdin=subprocess.DEVNULL,
            capture_output=True, encoding="utf-8-sig", errors="replace", timeout=30,
        )
        if success:
            self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        else:
            self.assertNotEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertFalse(self.marker.exists(), "inventory operation executed a synthetic tool")
        return proc

    def report(self, *args, **kwargs):
        return json.loads(self.run_ps(*args, "-Json", **kwargs).stdout)

    def file(self, relative):
        path = self.base / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        # A real execution would leave a visible marker. Merely reading is safe.
        path.write_text(f"from pathlib import Path\nPath({str(self.marker)!r}).write_text('executed')\n",
                        encoding="utf-8")
        return path

    def store(self, tools):
        self.agent.mkdir(parents=True, exist_ok=True)
        table = {"version": 1, "updatedAt": "synthetic", "scanRoots": [],
                 "tools": tools, "custom": {"owner": "synthetic fixture"}}
        self.inventory.write_text(json.dumps(table, ensure_ascii=False, indent=2), encoding="utf-8")

    def snapshot(self):
        return self.inventory.read_bytes(), self.inventory.stat().st_mtime_ns

    def test_lookup_missing_and_empty_list_never_create_profile(self):
        result = self.report("-Lookup", "synthetic", wrapper=True)
        self.assertEqual((result["status"], result["reason"]), ("unknown", "inventory_missing"))
        self.assertEqual(Path(result["inventory"]), self.inventory)
        self.assertEqual(self.report("-List")["tools"], {})
        self.assertFalse(self.agent.exists())

    def test_add_lookup_exact_readonly_and_wrapper(self):
        tool = self.file("tools with spaces/entry[1].py")
        table = self.report("-Add", "Custom[1]", "-Path", tool, wrapper=True)
        self.assertEqual(set(table["tools"]), {"custom[1]"})
        self.assertEqual(Path(table["tools"]["custom[1]"]["path"]), tool)
        # Preserve all original fields and formatting, not just parsed values.
        data = json.loads(self.inventory.read_text(encoding="utf-8"))
        data["tools"]["custom[1]"]["private"] = {"notes": ["do not rewrite", "合成"]}
        self.inventory.write_text(json.dumps(data, indent=3, ensure_ascii=False), encoding="utf-8")
        before = self.snapshot()
        for name, status in (("CUSTOM[1]", "ok"), ("Custom*", "unknown"), ("Custom", "unknown")):
            result = self.report("-Lookup", name)
            self.assertEqual(result["status"], status)
            self.assertEqual(self.snapshot(), before)
        result = self.report("-Lookup", "custom[1]", wrapper=True)
        self.assertEqual(result["reason"], "path_checked")
        self.assertEqual(self.snapshot(), before)
        listed = self.run_ps("-List", wrapper=True).stdout
        self.run_ps("-Lookup", "custom[1]", "-Prune", wrapper=True, success=False)
        self.assertIn("[PRESENT]", listed)
        self.assertNotIn("READY", listed)
        self.assertEqual(self.snapshot(), before)
        replacement = self.file("tools with spaces/replacement.py")
        result = self.report("-Add", "CUSTOM[1]", "-Path", replacement)
        self.assertEqual(Path(result["tools"]["custom[1]"]["path"]), replacement)
        self.assertEqual(result["tools"]["custom[1]"]["private"], data["tools"]["custom[1]"]["private"])

    def test_lookup_status_and_no_also_fallback(self):
        alive = self.file("tools/alive.py")
        invalid_exe = self.file("tools/invalid.exe")
        # Minimal synthetic PE header: metadata only, never a runnable program.
        pe = bytearray(90)
        pe[:2] = b"MZ"
        pe[60:64] = (64).to_bytes(4, "little")
        pe[64:68] = b"PE\x00\x00"
        pe[84:86] = (2).to_bytes(2, "little")
        pe[86:88] = (2).to_bytes(2, "little")
        pe[88:90] = (0x10B).to_bytes(2, "little")
        header_only = invalid_exe.with_name("header_only.exe")
        header_only.write_bytes(pe)
        tools = {
            "gone": {"path": str(self.base / "gone[1].py"), "also": [str(alive)], "state": "ok"},
            "directory": {"path": str(alive.parent)},
            "relative": {"path": "tools/alive.py"},
            "badexe": {"path": str(invalid_exe)},
            "header_only": {"path": str(header_only)},
        }
        if os.name != "nt":
            executable = self.file("tools/native_entry")
            executable.chmod(0o755)
            no_exec = self.file("tools/not_executable")
            no_exec.chmod(0o644)
            tools.update(native={"path": str(executable)}, noexec={"path": str(no_exec)})
        self.store(tools)
        before = self.snapshot()
        cases = {"gone": ("missing", "path_missing"), "directory": ("stale", "not_file"),
                 "relative": ("stale", "invalid_path"),
                 "badexe": ("stale", "invalid_executable" if os.name == "nt" else "unsupported_type"),
                 "header_only": ("ok", "path_checked") if os.name == "nt" else ("stale", "unsupported_type")}
        if os.name != "nt":
            cases.update(native=("ok", "path_checked"), noexec=("stale", "not_executable"))
        for name, expected in cases.items():
            with self.subTest(name=name):
                result = self.report("-Lookup", name)
                self.assertEqual((result["status"], result["reason"]), expected)
                self.assertEqual(self.snapshot(), before)

    def test_dryrun_add_scan_and_prune_preserve_bytes_and_mtime(self):
        tool = self.file("scan/App/app.py")
        preview = self.report("-ScanRoot", tool.parent.parent, "-DryRun", wrapper=True)
        self.assertIn("app", preview["tools"])
        self.assertFalse(self.agent.exists())
        self.report("-Add", "manual", "-Path", tool, "-DryRun")
        self.assertFalse(self.agent.exists())
        self.store({"gone": {"path": str(self.base / "gone.py"), "state": "ok"}})
        before = self.snapshot()
        for args in (("-ScanRoot", tool.parent.parent), ("-Add", "manual", "-Path", tool), ("-Prune",)):
            with self.subTest(args=args):
                preview = self.report(*args, "-DryRun")
                if args[0] == "-Prune":
                    self.assertEqual(preview["tools"]["gone"]["state"], "missing")
                self.assertEqual(self.snapshot(), before)

    def test_scan_explicit_roots_skips_dependency_trees_and_merges(self):
        scan = self.base / "scan"
        self.file("scan/root_entry.py")
        self.file("scan/App/app.py")
        self.file("scan/App/bin/secondary.py")
        self.file("scan/App/bin/deeper/too_deep.py")
        self.file("scan/Other/other.py")
        excluded = ["node_modules", ".venv", "site-packages", "pkg.dist-info", "lib", "tests"]
        for index, dirname in enumerate(excluded):
            self.file(f"scan/{dirname}/root_dep_{index}.py")
            self.file(f"scan/App/{dirname}/nested_dep_{index}.py")
        self.file("scan/python312/runtime_entry.py")
        self.file("scan/App/__init__.py")
        self.file("scan/App/uninstall.py")
        self.file("unrequested/outside.py")
        existing = self.file("preexisting/kept.py")
        self.store({"kept": {"path": str(existing), "state": "ok", "custom": "preserve"}})
        result = self.report("-ScanRoot", scan.as_posix(), "-MaxDepth", "2")
        self.assertEqual(set(result["tools"]), {"kept", "root_entry", "app", "secondary", "other"})
        self.assertEqual(result["tools"]["kept"]["custom"], "preserve")
        self.assertEqual([Path(p) for p in result["scanRoots"]], [scan])
        # An explicitly supplied second root merges without rescanning old roots.
        second = self.file("second/extra.py").parent
        self.file("scan/new_but_not_requested.py")
        result = self.report("-ScanRoot", second, wrapper=True)
        self.assertIn("extra", result["tools"])
        self.assertNotIn("new_but_not_requested", result["tools"])
        self.assertEqual({Path(p) for p in result["scanRoots"]}, {scan, second})

    def test_scan_group_limit_depth_and_duplicate_candidates(self):
        scan = self.base / "scan"
        self.file("scan/App/app.py")
        self.file("scan/App/helper.py")
        self.file("scan/Other/other.py")
        self.file("scan/root_entry.py")
        preview = self.report("-ScanRoot", scan, "-MaxPerDir", "1", "-DryRun")
        self.assertEqual(set(preview["tools"]), {"app", "other", "root_entry"})
        preview = self.report("-ScanRoot", scan, "-MaxDepth", "0", "-DryRun")
        self.assertEqual(set(preview["tools"]), {"root_entry"})
        first = self.file("first/dup.py")
        second = self.file("another/dup.py")
        self.report("-ScanRoot", first.parent)
        result = self.report("-ScanRoot", second.parent)
        entry = result["tools"]["dup"]
        self.assertIsInstance(entry["also"], list)
        self.assertEqual({Path(entry["path"]), *(Path(p) for p in entry["also"])}, {first, second})

    def test_prune_marks_without_deleting_or_following_also(self):
        alive = self.file("tools/alive.py")
        deleted = self.file("tools/deleted.py")
        self.store({"alive": {"path": str(alive), "state": "missing", "custom": 7},
                    "deleted": {"path": str(deleted), "state": "ok", "also": [str(alive)]}})
        deleted.unlink()
        result = self.report("-Prune", wrapper=True)
        self.assertEqual(set(result["tools"]), {"alive", "deleted"})
        self.assertEqual(result["tools"]["alive"]["state"], "ok")
        self.assertEqual(result["tools"]["alive"]["custom"], 7)
        self.assertEqual(result["tools"]["deleted"]["state"], "missing")
        self.assertTrue(alive.exists())
        self.assertEqual(json.loads(self.inventory.read_text(encoding="utf-8")), result)

    def test_bad_json_never_overwritten(self):
        tool = self.file("tools/tool.py")
        self.agent.mkdir()
        for raw in (b'{"tools": ', b'{"tools": []}', b'\xff\xfe invalid utf8'):
            with self.subTest(raw=raw):
                self.inventory.write_bytes(raw)
                before = self.snapshot()
                result = self.report("-Lookup", "tool", wrapper=True)
                self.assertEqual((result["status"], result["reason"]), ("unknown", "inventory_unreadable"))
                for args in (("-Add", "tool", "-Path", tool), ("-ScanRoot", tool.parent), ("-Prune",)):
                    self.run_ps(*args, wrapper=True, success=False)
                    self.assertEqual(self.snapshot(), before)

    def test_invalid_add_fails_without_creating_inventory(self):
        self.run_ps("-Add", "synthetic", wrapper=True, success=False)
        self.run_ps("-Add", "synthetic", "-Path", self.base, wrapper=True, success=False)
        self.assertFalse(self.agent.exists())


class ScriptFormatTests(unittest.TestCase):
    def test_ps1_utf8_bom_crlf(self):
        for path in (SCRIPT, WRAPPER):
            with self.subTest(path=path):
                raw = path.read_bytes()
                self.assertTrue(raw.startswith(b"\xef\xbb\xbf"))
                raw.decode("utf-8-sig")
                self.assertIn(b"\r\n", raw)
                self.assertNotIn(b"\n", raw.replace(b"\r\n", b""))
                self.assertNotIn(b"\r", raw.replace(b"\r\n", b""))


def load_tests(loader, tests, pattern):
    suite = loader.loadTestsFromTestCase(ScriptFormatTests)
    seen = set()
    for name in ("powershell", "pwsh"):
        executable = shutil.which(name)
        if executable and os.path.normcase(os.path.realpath(executable)) not in seen:
            seen.add(os.path.normcase(os.path.realpath(executable)))
            host_tests = type(f"{name}_LocalToolsTests", (LocalToolsTests,), {"shell": executable})
            suite.addTests(loader.loadTestsFromTestCase(host_tests))
    if not seen:
        @unittest.skip("No PowerShell host available; behavior tests were not run")
        class MissingPowerShell(unittest.TestCase):
            def test_host_available(self):
                pass
        suite.addTests(loader.loadTestsFromTestCase(MissingPowerShell))
    return suite


if __name__ == "__main__":
    unittest.main(verbosity=2)
