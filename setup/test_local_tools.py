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
        self.env.update(SEEP_AGENT_DIR=str(self.agent), PI_CODING_AGENT_DIR=str(self.agent),
                        USERPROFILE=str(self.base / 'synthetic-home'),
                        HOME=str(self.base / 'synthetic-home'))
        self.marker = self.base / "must-not-execute.txt"

    def run_ps(self, *args, wrapper=False, success=True, env=None):
        proc = subprocess.run(
            [self.shell, "-NoLogo", "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass",
             "-File", str(WRAPPER if wrapper else SCRIPT), *map(str, args)],
            env=self.env if env is None else env, cwd=self.base, stdin=subprocess.DEVNULL,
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

    def test_legacy_metadata_defaults_are_readonly_and_not_filename_verification(self):
        tool = self.file('legacy/app-cli.py')
        unknown = {'future': {'keep': [1, '合成']}}
        self.store({'legacy': {'path': str(tool), 'state': 'ok', **unknown},
                    'gone': {'path': str(self.base / 'gone.py'), 'also': [str(tool)]}})
        before = self.snapshot()
        result = self.report('-Lookup', 'LEGACY', wrapper=True)
        self.assertEqual((result['control'], result['controlStatus'], result['controlEvidence']),
                         ('unknown', 'unverified', 'not_assessed'))
        self.assertEqual(Path(result['root']), tool.parent)
        listed = self.report('-List', wrapper=True)
        self.assertEqual(listed['tools']['legacy']['future'], unknown['future'])
        self.assertEqual(listed['custom']['owner'], 'synthetic fixture')
        self.assertEqual(listed['tools']['legacy']['control'], 'unknown')
        self.assertEqual(listed['tools']['gone']['controlStatus'], 'unverified')
        self.assertIn('controlStatus: unverified', self.run_ps('-List').stdout)
        self.assertEqual(self.snapshot(), before)
        # Explicit management saves compatible flat defaults without a new version.
        managed = self.report('-Prune')
        self.assertEqual(managed['version'], 1)
        self.assertEqual(managed['tools']['legacy']['future'], unknown['future'])
        self.assertEqual(managed['tools']['gone']['state'], 'missing')

    def test_manual_control_notes_lookup_and_list(self):
        tool = self.file('manual/entry.py')
        entry = self.report('-Add', 'manual', '-Path', tool, '-Control', 'CLI',
                            '-Notes', '合成备注; do not execute', wrapper=True)['tools']['manual']
        self.assertEqual((entry['control'], entry['controlStatus'], entry['controlEvidence']),
                         ('cli', 'declared', 'manual_declaration'))
        self.assertEqual(Path(entry['root']), tool.parent)
        before = self.snapshot()
        lookup = self.report('-Lookup', 'manual', wrapper=True)
        for field in ('control', 'controlStatus', 'controlEvidence', 'notes', 'root'):
            self.assertEqual(lookup[field], entry[field])
        listed = self.run_ps('-List').stdout
        for value in ('control: cli', 'controlStatus: declared', 'manual_declaration', '合成备注'):
            self.assertIn(value, listed)
        self.assertIn('control: cli', self.run_ps('-Lookup', 'manual').stdout)
        self.assertEqual(self.snapshot(), before)
        documented = self.report('-Add', 'manual', '-Path', tool, '-Control', 'cli',
                                 '-ControlStatus', 'documented', '-ControlEvidence',
                                 'synthetic README.md: Usage; statically read', '-DryRun')
        self.assertEqual(documented['tools']['manual']['controlStatus'], 'documented')
        self.assertEqual(self.snapshot(), before)
        # Notes alone retain the declaration; explicit empty string clears notes.
        entry = self.report('-Add', 'manual', '-Path', tool, '-Notes', '', wrapper=True)['tools']['manual']
        self.assertEqual(entry['notes'], '')
        self.assertEqual(entry['controlStatus'], 'declared')
        for status in ('unverified', 'documented', 'help_checked'):
            with self.subTest(status=status):
                entry = self.report('-Add', 'manual', '-Path', tool, '-Control', 'headless',
                                    '-ControlStatus', status, '-ControlEvidence',
                                    'synthetic fixture evidence; caller supplied', wrapper=True)['tools']['manual']
                self.assertEqual(entry['controlStatus'], status)
                self.assertEqual(entry['control'], 'headless')
                self.assertEqual(entry['controlEvidence'], 'synthetic fixture evidence; caller supplied')

    def test_scan_control_candidates_remain_unverified(self):
        expected = {'ordinary': 'unknown', 'script': 'unknown', 'client': 'unknown',
                    'headlessish': 'unknown', 'mcpish': 'unknown', 'app-cli': 'cli',
                    'analyzeHeadless': 'headless', 'app.headless': 'headless',
                    'app_mcp': 'mcp', 'app-gui': 'gui'}
        for name in expected:
            self.file(f'candidates/{name}.exe' if name == 'ordinary' else f'candidates/{name}.py')
        result = self.report('-ScanRoot', self.base / 'candidates', '-MaxPerDir', 30, wrapper=True)
        self.assertEqual(set(result['tools']), {name.lower() for name in expected})
        for name, mode in expected.items():
            with self.subTest(name=name):
                entry = result['tools'][name.lower()]
                self.assertEqual(entry['control'], mode)
                self.assertEqual(entry['controlStatus'], 'unverified')
                basis = 'not_assessed' if mode == 'unknown' else f'entry_name_candidate: {name}'
                self.assertEqual(entry['controlEvidence'], basis)
                self.assertEqual(Path(entry['root']), self.base / 'candidates')
        self.assertNotIn('READY', self.run_ps('-List').stdout)

    def test_scan_same_entry_preserves_manual_evidence_and_notes(self):
        tool = self.file('rescan/app-mcp.py')
        entry = self.report('-Add', 'app-mcp', '-Path', tool, '-Control', 'mcp',
                            '-ControlStatus', 'documented', '-ControlEvidence',
                            'synthetic local docs; transport only', '-Notes', 'not host connected')['tools']['app-mcp']
        result = self.report('-ScanRoot', tool.parent, wrapper=True)
        for field in ('control', 'controlStatus', 'controlEvidence', 'notes'):
            self.assertEqual(result['tools']['app-mcp'][field], entry[field])
        before = self.snapshot()
        lookup = self.report('-Lookup', 'app-mcp')
        self.assertEqual(lookup['status'], 'ok')
        self.assertEqual(lookup['controlStatus'], 'documented')
        self.assertNotIn('ready', json.dumps(lookup).lower())
        self.assertEqual(self.snapshot(), before)

    def test_scan_primary_switch_resets_control_but_keeps_annotations(self):
        old = self.file('old/very-long-auxiliary-folder/test/dup.py')
        new = self.file('new/dup/dup.py')
        self.report('-Add', 'dup', '-Path', old, '-Control', 'cli', '-ControlStatus',
                    'help_checked', '-ControlEvidence', 'synthetic prior help', '-Notes', 'retain note')
        result = self.report('-ScanRoot', self.base / 'new')
        entry = result['tools']['dup']
        self.assertEqual(Path(entry['path']), new)
        self.assertEqual(Path(entry['root']), new.parent)
        self.assertEqual((entry['control'], entry['controlStatus'], entry['controlEvidence']),
                         ('unknown', 'unverified', 'not_assessed'))
        self.assertEqual(entry['notes'], 'retain note')
        self.assertIn(old, [Path(p) for p in entry['also']])
        # Adding only another candidate cannot change the primary's evidence.
        self.report('-Add', 'dup', '-Path', new, '-Control', 'gui')
        result = self.report('-ScanRoot', old.parent)
        self.assertEqual(result['tools']['dup']['control'], 'gui')
        self.assertEqual(result['tools']['dup']['controlStatus'], 'declared')

    def test_add_path_change_resets_control_and_supports_explicit_override(self):
        old = self.file('old/app.py')
        new = self.file('new/app-cli.ps1')
        self.report('-Add', 'app', '-Path', old, '-Control', 'gui', '-Notes', 'retain')
        entry = self.report('-Add', 'app', '-Path', new, wrapper=True)['tools']['app']
        self.assertEqual(Path(entry['root']), new.parent)
        self.assertEqual(entry['ext'], '.ps1')
        self.assertEqual((entry['control'], entry['controlStatus']), ('cli', 'unverified'))
        self.assertEqual(entry['notes'], 'retain')
        entry = self.report('-Add', 'app', '-Path', old, '-Control', 'unknown')['tools']['app']
        self.assertEqual((entry['control'], entry['controlStatus']), ('unknown', 'declared'))
        self.assertEqual(Path(entry['root']), old.parent)

    def test_deep_unknown_fields_survive_list_and_management(self):
        tool = self.file('deep/entry.py')
        deep = {'leaf': [None, True, False, 23, 1.25, '合成 \\" { [ ] }', [], {}]}
        for _ in range(16):
            deep = {'future': [deep]}
        self.store({'entry': {'path': str(tool), 'future': deep}})
        table = json.loads(self.inventory.read_text(encoding='utf-8'))
        table['custom'] = deep
        self.inventory.write_text(json.dumps(table, ensure_ascii=False), encoding='utf-8')
        before = self.snapshot()
        listed = self.report('-List', wrapper=True)
        self.assertEqual(listed['custom'], deep)
        self.assertEqual(listed['tools']['entry']['future'], deep)
        self.assertEqual(self.snapshot(), before)
        for args in (('-Add', 'entry', '-Path', tool), ('-Prune',), ('-ScanRoot', tool.parent)):
            with self.subTest(args=args):
                result = self.report(*args)
                saved = json.loads(self.inventory.read_text(encoding='utf-8'))
                self.assertEqual(saved, result)
                self.assertEqual(saved['custom'], deep)
                self.assertEqual(saved['tools']['entry']['future'], deep)

    def test_json_depth_boundary_preserves_structure(self):
        tool = self.file('boundary/entry.py')
        # Root object + 99 containers in custom = 100 supported levels.
        deep = 'leaf with escaped quote \\" and brackets { [ ] }'
        for index in range(99):
            deep = {'next': deep} if index % 2 else [deep]
        self.store({'entry': {'path': str(tool)}})
        table = json.loads(self.inventory.read_text(encoding='utf-8'))
        table['custom'] = deep
        self.inventory.write_text(json.dumps(table), encoding='utf-8')
        before = self.snapshot()
        self.assertEqual(self.report('-List')['custom'], deep)
        self.assertEqual(self.snapshot(), before)
        result = self.report('-Add', 'entry', '-Path', tool, wrapper=True)
        self.assertEqual(result['custom'], deep)
        self.assertEqual(json.loads(self.inventory.read_text(encoding='utf-8')), result)

    def test_unsupported_json_depth_fails_without_output_or_rewrite(self):
        tool = self.file('too-deep/entry.py')
        self.agent.mkdir()
        for levels in (101, 150):
            deep = {'leaf': 'synthetic'}
            for _ in range(levels - 2):
                deep = {'next': deep}
            table = {'tools': {'entry': {'path': str(tool)}}, 'custom': deep}
            raw = b'\xef\xbb\xbf' + json.dumps(table, indent=2).replace('\n', '\r\n').encode('utf-8')
            self.inventory.write_bytes(raw)
            before = self.snapshot()
            for args in (('-List',), ('-Add', 'entry', '-Path', tool),
                         ('-Prune',), ('-ScanRoot', tool.parent)):
                with self.subTest(levels=levels, args=args):
                    proc = self.run_ps(*args, '-Json', wrapper=True, success=False)
                    self.assertEqual(proc.stdout.strip(), '')
                    # PowerShell 7 decorates and wraps stderr; check stable fragments.
                    self.assertIn('JSON exceeds', proc.stderr)
                    self.assertIn('100', proc.stderr)
                    self.assertEqual(self.snapshot(), before)

    def test_add_same_entry_preserves_manual_evidence_and_unknown_fields(self):
        tool = self.file('same/entry.py')
        self.store({'entry': {'path': str(tool), 'control': 'mcp',
                             'controlStatus': 'documented', 'controlEvidence': 'synthetic docs',
                             'notes': 'retain', 'private': {'keep': [1, '合成']}}})
        original = json.loads(self.inventory.read_text(encoding='utf-8'))['tools']['entry']
        entry = self.report('-Add', 'ENTRY', '-Path', tool, wrapper=True)['tools']['entry']
        for field in ('control', 'controlStatus', 'controlEvidence', 'notes', 'private'):
            self.assertEqual(entry[field], original[field])

    def test_add_case_only_path_comparison_follows_platform(self):
        old = self.file('case/Entry.py')
        new = old.with_name('entry.py')
        if os.name != 'nt':
            self.file('case/entry.py')
        self.store({'entry': {'path': str(old), 'control': 'gui',
                             'controlStatus': 'help_checked', 'controlEvidence': 'synthetic old help',
                             'notes': 'retain', 'private': 17}})
        entry = self.report('-Add', 'entry', '-Path', new, wrapper=True)['tools']['entry']
        self.assertEqual(entry['path'], str(new))
        expected = ('gui', 'help_checked', 'synthetic old help') if os.name == 'nt' else (
            'unknown', 'unverified', 'not_assessed')
        self.assertEqual(tuple(entry[field] for field in ('control', 'controlStatus', 'controlEvidence')),
                         expected)
        self.assertEqual(entry['notes'], 'retain')
        self.assertEqual(entry['private'], 17)

    def test_scan_case_only_path_comparison_follows_platform(self):
        actual = self.file('scan-case/entry.py')
        stored = actual.with_name('Entry.py')
        # On Unix Entry.py is a different entry, deliberately outside this scan's candidates.
        self.store({'entry': {'path': str(stored), 'control': 'mcp',
                             'controlStatus': 'documented', 'controlEvidence': 'synthetic docs',
                             'lastSeen': 'synthetic-before', 'also': [], 'notes': 'retain'}})
        entry = self.report('-ScanRoot', actual.parent, wrapper=True)['tools']['entry']
        self.assertEqual(entry['path'], str(stored))
        self.assertEqual((entry['control'], entry['controlStatus'], entry['controlEvidence']),
                         ('mcp', 'documented', 'synthetic docs'))
        self.assertEqual(entry['notes'], 'retain')
        if os.name == 'nt':
            self.assertNotEqual(entry['lastSeen'], 'synthetic-before')
            self.assertEqual(entry['also'], [])
        else:
            self.assertEqual(entry['lastSeen'], 'synthetic-before')
            self.assertEqual(entry['also'], [str(actual)])

    def test_metadata_validation_cannot_change_inventory(self):
        tool = self.file('validation/tool.py')
        cases = [('-Control', 'cli'), ('-Notes', 'no add'),
                 ('-Add', 'tool', '-Path', tool, '-Control', 'invalid'),
                 ('-Add', 'tool', '-Path', tool, '-ControlStatus', 'declared'),
                 ('-Add', 'tool', '-Path', tool, '-ControlEvidence', 'basis'),
                 ('-Add', 'tool', '-Path', tool, '-Control', 'cli', '-ControlStatus', 'verified'),
                 ('-Add', 'tool', '-Path', tool, '-Control', 'cli', '-ControlStatus', 'documented'),
                 ('-Add', 'tool', '-Path', tool, '-Control', 'cli', '-ControlStatus', 'help_checked',
                  '-ControlEvidence', ' '),
                 ('-Lookup', 'tool', '-Control', 'cli'), ('-AgentDir', ' ')]
        for args in cases:
            with self.subTest(args=args):
                self.run_ps(*args, wrapper=True, success=False)
                self.assertFalse(self.agent.exists())
        self.report('-Add', 'tool', '-Path', tool)
        before = self.snapshot()
        self.run_ps('-ScanRoot', tool.parent, '-Control', 'headless', success=False)
        self.assertEqual(self.snapshot(), before)

    def test_agent_dir_overrides_env_without_touching_other_profiles(self):
        self.store({'original': {'path': str(self.base / 'original.py'), 'custom': 17}})
        before = self.snapshot()
        dsh = self.base / 'actual DSH_HOME'
        tool = self.file('dsh-tools/entry.py')
        result = self.report('-AgentDir', dsh, '-Lookup', 'entry', wrapper=True)
        self.assertEqual(Path(result['inventory']), dsh / 'tools.json')
        self.assertFalse(dsh.exists())
        self.report('-AgentDir', dsh, '-Add', 'entry', '-Path', tool, '-Control', 'cli',
                    '-Notes', 'explicit DSH root', '-DryRun', wrapper=True)
        self.assertFalse(dsh.exists())
        self.report('-AgentDir', dsh, '-Add', 'entry', '-Path', tool, '-Control', 'cli', wrapper=True)
        dsh_inventory = dsh / 'tools.json'
        self.assertTrue(dsh_inventory.exists())
        self.assertFalse((dsh / 'agent').exists())
        result = self.report('-AgentDir', dsh, '-Lookup', 'entry')
        self.assertEqual(result['control'], 'cli')
        self.assertEqual(self.snapshot(), before)
        self.assertEqual(set(self.report('-List')['tools']), {'original'})

    def test_env_priority_and_tilde_default_use_only_temp_profiles(self):
        tool = self.file('profile-tools/entry.py')
        seep = self.agent
        pi = self.base / 'pi-profile'
        env = self.env.copy()
        env['PI_CODING_AGENT_DIR'] = str(pi)
        self.report('-Add', 'seep', '-Path', tool, env=env)
        self.assertTrue((seep / 'tools.json').exists())
        self.assertFalse(pi.exists())
        env.pop('SEEP_AGENT_DIR')
        self.report('-Add', 'pi', '-Path', tool, env=env)
        self.assertTrue((pi / 'tools.json').exists())
        env.pop('PI_CODING_AGENT_DIR')
        default = Path(env['USERPROFILE'] if os.name == 'nt' else env['HOME']) / '.pi' / 'agent'
        self.report('-Add', 'default', '-Path', tool, env=env)
        self.assertTrue((default / 'tools.json').exists())
        dsh = default.parents[1] / '.dsh'
        result = self.report('-AgentDir', '~/.dsh', '-Lookup', 'entry', env=env)
        self.assertEqual(Path(result['inventory']), dsh / 'tools.json')
        self.assertFalse(dsh.exists())
        self.report('-AgentDir', '~/.dsh', '-Add', 'dsh', '-Path', tool, env=env, wrapper=True)
        self.assertTrue((dsh / 'tools.json').exists())
        self.assertEqual(set(self.report('-List', env=env)['tools']), {'default'})
        self.assertEqual(set(self.report('-List')['tools']), {'seep'})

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
