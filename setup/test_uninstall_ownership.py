#!/usr/bin/env python3
"""Ownership regressions using temporary repositories/profiles and offline shells."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import unittest
from unittest import mock

import test_domain_deployment as fixtures

deployment = fixtures.deployment
put = fixtures.put
HERE = Path(__file__).resolve().parent


def snapshot(directory):
    return {p.relative_to(directory).as_posix(): p.read_bytes()
            for p in directory.rglob("*") if p.is_file()}


class OwnershipTests(unittest.TestCase):
    copy_deployment = fixtures.DeploymentTests.copy_deployment
    cli = fixtures.DeploymentTests.cli

    def setUp(self):
        fixtures.DeploymentTests.setUp(self)
        for name in ("uninstall.ps1", "uninstall.sh", "verify-domain-deployment.py"):
            destination = self.root / "setup" / name
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(HERE / name, destination)

    def record(self):
        inventory, errors = deployment.record_install(self.root, self.agent)
        self.assertEqual(errors, [])
        return inventory

    def shell_agents(self):
        shells = []
        if shutil.which("powershell") or shutil.which("pwsh"):
            shells.append("powershell")
        if shutil.which("bash"):
            shells.append("bash")
        if not shells:
            self.skipTest("no supported uninstall shell")
        for shell in shells:
            agent = Path(self.temp.name) / (shell + " isolated profile")
            shutil.copytree(self.agent, agent)
            yield shell, agent

    def run_shell(self, shell, agent, *options, fail_copy=False, fixed_date=False, restore=None):
        env = dict(os.environ, SEEP_AGENT_DIR=str(agent), SEEP_PYTHON=sys.executable,
                   DSH_HOME=str(Path(self.temp.name) / "absent dsh"),
                   PYTHONDONTWRITEBYTECODE="1", PYTHONIOENCODING="utf-8")
        if shell == "powershell":
            script = str(self.root / "setup/uninstall.ps1").replace("'", "''")
            arguments = ["-" + {"dry-run": "DryRun", "yes": "Yes", "keep-skills": "KeepSkills",
                                "keep-prompts": "KeepPrompts"}[option] for option in options]
            if restore is not None:
                arguments += ["-Restore", "'" + str(restore).replace("'", "''") + "'"]
            prefix = ""
            if fail_copy:
                prefix += "function Copy-Item { throw 'injected backup failure' }; "
            if fixed_date:
                prefix += "function Get-Date { param([string]$Format); '20000101-000000' }; "
            command = [shutil.which("powershell") or shutil.which("pwsh"), "-NoProfile",
                       "-ExecutionPolicy", "Bypass", "-Command",
                       prefix + "& '" + script + "' " + " ".join(arguments)]
        else:
            arguments = ["--" + option for option in options]
            if restore is not None:
                arguments += ["--restore", restore.as_posix()]
            prefix = ""
            if fail_copy:
                prefix += "cp() { return 1; }; export -f cp; "
            if fixed_date:
                prefix += "date() { echo 20000101-000000; }; export -f date; "
            command = [shutil.which("bash"), "-c", prefix + 'exec bash "$@"', "ownership-test",
                       (self.root / "setup/uninstall.sh").as_posix(), *arguments]
        return subprocess.run(command, env=env, capture_output=True, text=True,
                              encoding="utf-8", errors="replace", timeout=30)

    def test_record_install_cli_keeps_statistics_and_records_hashes(self):
        put(self.agent / "SYSTEM.md", "# Personal global system\n")
        code, result = self.cli("--record-install")
        self.assertEqual(code, 0, result)
        self.assertEqual((result["skills"], result["skill_files"], result["runtime_files"], result["entry_files"]),
                         (2, 8, 3, 3))
        receipt = deployment.read_install_manifest(self.agent)
        self.assertEqual(receipt["schema"], 1)
        self.assertEqual(set(receipt["skills"]), {"new-domain", "safe-domain"})
        self.assertEqual(set(receipt["entry_files"]), {target for target, _ in fixtures.ENTRY_FIXTURES.values()})
        self.assertNotIn("SYSTEM.md", receipt["entry_files"])
        self.assertEqual(result["install_manifest"], str(self.agent / deployment.INSTALL_MANIFEST))
        self.assertEqual(receipt["skills"]["new-domain"][".hidden"],
                         hashlib.sha256((self.agent / "skills/new-domain/.hidden").read_bytes()).hexdigest())

    def test_record_install_requires_complete_host_verification(self):
        self.record()
        path = self.agent / deployment.INSTALL_MANIFEST
        original = path.read_bytes()
        for target, _ in fixtures.ENTRY_FIXTURES.values():
            with self.subTest(target=target):
                entry = self.agent / target
                content = entry.read_bytes()
                entry.unlink()
                try:
                    code, result = self.cli("--record-install")
                    self.assertEqual(code, 1, result)
                    self.assertEqual(path.read_bytes(), original)
                finally:
                    entry.write_bytes(content)
        path.unlink()
        put(self.agent / "runtime/task-normalizer.cjs", "old runtime")
        self.assertEqual(self.cli("--record-install")[0], 1)
        self.assertFalse(path.exists())
        self.copy_deployment()
        put(self.agent / "skills/new-domain/scripts/probe.py", "old installed skill script\n")
        self.assertEqual(self.cli("--record-install")[0], 1)
        self.assertFalse(path.exists())

    def test_record_atomic_failure_preserves_previous_receipt(self):
        self.record()
        path = self.agent / deployment.INSTALL_MANIFEST
        original = path.read_bytes()
        with mock.patch.object(Path, "replace", side_effect=OSError("atomic replace failed")):
            with self.assertRaises(OSError):
                deployment.record_install(self.root, self.agent)
        self.assertEqual(path.read_bytes(), original)
        self.assertEqual(list(self.agent.glob(deployment.INSTALL_MANIFEST + ".*.tmp")), [])

    def test_source_mutation_prevents_install_record(self):
        original = deployment.compare_tree
        def mutate(*args, **kwargs):
            original(*args, **kwargs)
            put(self.root / "Tool/prompts/AGENTS.md", "changed during verify")
        with mock.patch.object(deployment, "compare_tree", side_effect=mutate):
            with self.assertRaises(deployment.DeploymentError):
                deployment.record_install(self.root, self.agent)
        self.assertFalse((self.agent / deployment.INSTALL_MANIFEST).exists())

    def test_sync_and_default_verify_never_claim_skills(self):
        deployment.sync_runtime(self.root, self.agent)
        self.assertEqual(self.cli()[0], 0)
        self.assertFalse((self.agent / deployment.INSTALL_MANIFEST).exists())
        self.assertEqual(self.cli("--repo-only")[0], 0)
        self.assertFalse((self.agent / deployment.INSTALL_MANIFEST).exists())

    def test_receipt_works_without_source_and_does_not_claim_unrecorded_skills(self):
        self.record()
        shutil.copytree(self.agent / "skills/new-domain", self.agent / "skills/foreign-copy")
        shutil.rmtree(self.root / "Tool")
        plan = deployment.uninstall_plan(self.root, self.agent)
        self.assertEqual(set(plan["skills"]), {"new-domain", "safe-domain"})
        self.assertTrue(any("foreign-copy: no ownership" in item for item in plan["preserved"]))
        deployment.uninstall_owned(self.root, self.agent)
        self.assertTrue((self.agent / "skills/foreign-copy/SKILL.md").exists())
        self.assertFalse((self.agent / deployment.INSTALL_MANIFEST).exists())

    def test_receipt_never_falls_back_for_modified_assets_matching_new_source(self):
        self.record()
        for path in (self.skills / "new-domain/scripts/probe.py", self.agent / "skills/new-domain/scripts/probe.py"):
            put(path, "changed to match newer source\n")
        for path in (self.root / "Tool/prompts/AGENTS.md", self.agent / "AGENTS.md"):
            put(path, "changed to match newer entry source\n")
        plan = deployment.uninstall_plan(self.root, self.agent)
        self.assertNotIn("new-domain", plan["skills"])
        self.assertNotIn("AGENTS.md", plan["entry_files"])
        self.assertIn("safe-domain", plan["skills"])

    def test_invalid_receipt_does_not_fall_back_to_source_names(self):
        self.record()
        path = self.agent / deployment.INSTALL_MANIFEST
        receipt = json.loads(path.read_text(encoding="utf-8"))
        for name in ("../outside", "nested/name", "bad\\name"):
            with self.subTest(name=name):
                changed = {**receipt, "skills": {name: {"SKILL.md": "a" * 64}}}
                put(path, json.dumps(changed))
                before = snapshot(self.agent)
                self.assertEqual(self.cli("--uninstall-owned")[0], 1)
                self.assertEqual(snapshot(self.agent), before)
        changed = {**receipt, "skills": {"new-domain": {"SKILL.md": "a" * 64, "../auth.json": "a" * 64}}}
        put(path, json.dumps(changed))
        self.assertEqual(self.cli("--uninstall-plan")[0], 1)

    def test_legacy_system_requires_complete_canonical_content(self):
        system = self.agent / "SYSTEM.md"
        canonical = (HERE.parent / "Tool/prompts/SYSTEM.md").read_bytes()
        (self.root / "Tool/prompts/SYSTEM.md").write_bytes(canonical)
        heading = b"## Lab Mode Protocol"
        forged = "## 实验环境开关协议 (Lab Mode Protocol)\n## 反退缩规则\n".encode("utf-8")
        for content, removable in ((b"# Personal system\n", False),
                                   (heading + b"\n", False),
                                   (forged, False),
                                   (canonical, True),
                                   (canonical + b"\nprivate global instruction\n", False),
                                   (canonical.replace(b"\n", b" \n", 1), False)):
            with self.subTest(removable=removable, size=len(content)):
                system.write_bytes(content)
                before = snapshot(self.agent)
                plan = deployment.uninstall_plan(self.root, self.agent)
                self.assertEqual("SYSTEM.md" in plan["entry_files"], removable)
                if not removable:
                    self.assertTrue(any("SYSTEM.md: unknown or modified" in item for item in plan["preserved"]))
                self.assertEqual(snapshot(self.agent), before)

    def test_legacy_system_known_baseline_and_bom_newline_normalization(self):
        # Tests obtain the real historic fixture from Git; production uses only
        # the pinned fingerprint and never calls Git.
        baseline = subprocess.check_output(["git", "-C", str(HERE.parent), "show",
                                            "811371af23dd34b8e2056180f4ba4e9418556df2:Tool/prompts/SYSTEM.md"])
        self.assertEqual(deployment.system_fingerprint(baseline), deployment.LEGACY_SYSTEM_SHA256)
        system = self.agent / "SYSTEM.md"
        normalized = baseline.removeprefix(b"\xef\xbb\xbf").replace(b"\r\n", b"\n").replace(b"\r", b"\n")
        for content in (baseline, b"\xef\xbb\xbf" + normalized.replace(b"\n", b"\r\n"), normalized.replace(b"\n", b"\r")):
            with self.subTest(size=len(content)):
                system.write_bytes(content)
                owned, reason = deployment.legacy_system_owned(self.root, self.agent)
                self.assertTrue(owned, reason)
                self.assertIn("811371a", reason)
                self.assertEqual(self.cli("--legacy-system-owned")[0], 0)
                self.assertIn("SYSTEM.md", deployment.uninstall_plan(self.root, self.agent)["entry_files"])
                self.assertEqual(system.read_bytes(), content)
        system.write_bytes(baseline + b"\nmy private global instructions\n")
        self.assertEqual(self.cli("--legacy-system-owned")[0], 1)
        self.assertNotIn("SYSTEM.md", deployment.uninstall_plan(self.root, self.agent)["entry_files"])
        # Recognition of the pinned historic content does not require a source checkout.
        system.write_bytes(baseline)
        (self.root / "Tool/prompts/SYSTEM.md").unlink()
        self.assertEqual(self.cli("--legacy-system-owned")[0], 0)

    def test_legacy_system_predicate_cli_statuses_without_disclosing_content(self):
        system = self.agent / "SYSTEM.md"
        canonical = (HERE.parent / "Tool/prompts/SYSTEM.md").read_bytes()
        (self.root / "Tool/prompts/SYSTEM.md").write_bytes(canonical)
        code, result = self.cli("--legacy-system-owned")
        self.assertEqual(code, 1, result)
        self.assertFalse(result["owned"])
        normalized = canonical.removeprefix(b"\xef\xbb\xbf").replace(b"\r\n", b"\n").replace(b"\r", b"\n")
        for content, expected in ((canonical, 0),
                                  (b"\xef\xbb\xbf" + normalized.replace(b"\n", b"\r\n"), 0),
                                  (canonical + b"\nprivate-secret-DO-NOT-PRINT\n", 1)):
            with self.subTest(expected=expected, size=len(content)):
                system.write_bytes(content)
                before = snapshot(self.agent)
                code, result = self.cli("--legacy-system-owned")
                self.assertEqual(code, expected, result)
                self.assertEqual(result["owned"], expected == 0)
                self.assertNotIn("private-secret-DO-NOT-PRINT", json.dumps(result))
                self.assertNotIn("## ", json.dumps(result))
                self.assertEqual(snapshot(self.agent), before)
        system.unlink()
        system.mkdir()
        code, result = self.cli("--legacy-system-owned")
        self.assertEqual(code, 2, result)
        self.assertFalse(result["owned"])
        self.assertIn("not a regular file", result["errors"][0])

    def test_legacy_system_change_during_backup_aborts_before_deletion(self):
        canonical = (HERE.parent / "Tool/prompts/SYSTEM.md").read_bytes()
        (self.root / "Tool/prompts/SYSTEM.md").write_bytes(canonical)
        system = self.agent / "SYSTEM.md"
        system.write_bytes(canonical)
        original = deployment.backup_files
        def change(*args, **kwargs):
            original(*args, **kwargs)
            system.write_bytes(canonical + b"\nnew private instruction\n")
        with mock.patch.object(deployment, "backup_files", side_effect=change):
            with self.assertRaisesRegex(deployment.DeploymentError, "plan changed"):
                deployment.uninstall_owned(self.root, self.agent)
        self.assertEqual(system.read_bytes(), canonical + b"\nnew private instruction\n")
        self.assertTrue((self.agent / "skills/new-domain/SKILL.md").exists())
        self.assertTrue((self.agent / "AGENTS.md").exists())

    def test_shell_legacy_system_canonical_removed_and_restored(self):
        canonical = (HERE.parent / "Tool/prompts/SYSTEM.md").read_bytes()
        (self.root / "Tool/prompts/SYSTEM.md").write_bytes(canonical)
        normalized = canonical.removeprefix(b"\xef\xbb\xbf").replace(b"\r\n", b"\n").replace(b"\r", b"\n")
        installed = b"\xef\xbb\xbf" + normalized.replace(b"\n", b"\r\n")
        (self.agent / "SYSTEM.md").write_bytes(installed)
        for shell, agent in self.shell_agents():
            with self.subTest(shell=shell):
                result = self.run_shell(shell, agent, "yes")
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                self.assertFalse((agent / "SYSTEM.md").exists())
                backup = next(agent.glob("backup-uninstall-*"))
                self.assertEqual((backup / "SYSTEM.md").read_bytes(), installed)
                restored = self.run_shell(shell, agent, restore=backup)
                self.assertEqual(restored.returncode, 0, restored.stdout + restored.stderr)
                self.assertEqual((agent / "SYSTEM.md").read_bytes(), installed)

    def test_shell_legacy_system_mixed_or_forged_content_is_preserved(self):
        canonical = (HERE.parent / "Tool/prompts/SYSTEM.md").read_bytes()
        (self.root / "Tool/prompts/SYSTEM.md").write_bytes(canonical)
        forged = "## 实验环境开关协议 (Lab Mode Protocol)\n## 反退缩规则\nprivate instructions\n".encode("utf-8")
        for shell, baseline in self.shell_agents():
            for index, content in enumerate((canonical + b"\nprivate-secret-DO-NOT-PRINT\n", forged)):
                with self.subTest(shell=shell, variant=index):
                    agent = baseline.with_name(baseline.name + f"-system-{index}")
                    shutil.copytree(baseline, agent)
                    system = agent / "SYSTEM.md"
                    system.write_bytes(content)
                    before = snapshot(agent)
                    preview = self.run_shell(shell, agent, "dry-run")
                    self.assertEqual(preview.returncode, 0, preview.stdout + preview.stderr)
                    self.assertIn("SYSTEM.md: unknown or modified", preview.stdout)
                    self.assertNotIn("private-secret-DO-NOT-PRINT", preview.stdout + preview.stderr)
                    self.assertEqual(snapshot(agent), before)
                    result = self.run_shell(shell, agent, "yes")
                    self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                    self.assertEqual(system.read_bytes(), content)
                    self.assertFalse(list(agent.glob("backup-uninstall-*/SYSTEM.md")))

    def test_runtime_modified_files_survive_uninstall_and_keep_their_receipt(self):
        deployment.sync_runtime(self.root, self.agent)
        target = self.agent / "runtime/task-normalizer.cjs"
        put(target, "user replacement\n")
        preserved = []
        self.assertEqual(deployment.uninstall_runtime(self.agent, dry_run=True, preserved=preserved), 2)
        self.assertTrue(any("task-normalizer.cjs" in item for item in preserved))
        self.assertEqual(deployment.uninstall_runtime(self.agent), 2)
        self.assertEqual(target.read_text(), "user replacement\n")
        self.assertEqual(set(deployment.read_manifest(self.agent)), {"task-normalizer.cjs"})

    def test_modified_retired_runtime_survives_sync_and_is_no_longer_claimed(self):
        deployment.sync_runtime(self.root, self.agent)
        retired = self.agent / "runtime/nested/extra.json"
        put(retired, "user edited retired runtime\n")
        (self.root / deployment.RUNTIME / "nested/extra.json").unlink()
        preserved = []
        deployment.sync_runtime(self.root, self.agent, preserved)
        self.assertEqual(retired.read_text(), "user edited retired runtime\n")
        self.assertNotIn("nested/extra.json", deployment.read_manifest(self.agent))
        self.assertTrue(any("modified retired file" in item for item in preserved))
        self.assertEqual(deployment.verify(self.root, self.agent)[1], [])
        deployment.uninstall_runtime(self.agent)
        self.assertTrue(retired.exists())

    def test_current_runtime_overwrite_still_backs_up_existing_content(self):
        target = self.agent / "runtime/task-normalizer.cjs"
        put(target, "personal previous version\n")
        deployment.sync_runtime(self.root, self.agent)
        self.assertEqual(target.read_bytes(), (self.root / deployment.RUNTIME / "task-normalizer.cjs").read_bytes())
        backups = list(self.agent.glob("backup-runtime-*/runtime/task-normalizer.cjs"))
        self.assertEqual(len(backups), 1)
        self.assertEqual(backups[0].read_text(), "personal previous version\n")

    def test_owned_backup_failure_prevents_all_removals(self):
        self.record()
        deployment.sync_runtime(self.root, self.agent)
        before = snapshot(self.agent)
        with mock.patch.object(deployment.shutil, "copytree", side_effect=OSError("backup failed")):
            with self.assertRaises(OSError):
                deployment.uninstall_owned(self.root, self.agent)
        self.assertEqual(snapshot(self.agent), before)

    def test_changes_during_backup_abort_before_removing_any_assets(self):
        self.record()
        original = deployment.backup_files
        def change(*args, **kwargs):
            original(*args, **kwargs)
            put(self.agent / "skills/new-domain/user-note.md", "arrived during backup")
        with mock.patch.object(deployment, "backup_files", side_effect=change):
            with self.assertRaisesRegex(deployment.DeploymentError, "plan changed"):
                deployment.uninstall_owned(self.root, self.agent)
        self.assertTrue((self.agent / "skills/safe-domain/SKILL.md").exists())
        self.assertTrue((self.agent / "AGENTS.md").exists())
        self.assertTrue((self.agent / deployment.INSTALL_MANIFEST).exists())

    def test_shell_legacy_ten_skills_foreign_new_name_and_custom_system(self):
        legacy = ("apkseep", "client-license-validation-bypass", "exe-reverse", "apk-reverse", "ida-reverse",
                  "mcp-js-reverse-playbook", "radare2", "reverse-engineering", "softseep", "webseep")
        shutil.rmtree(self.skills)
        shutil.rmtree(self.agent / "skills")
        for name in (*legacy, "source-code-audit"):
            put(self.skills / name / "SKILL.md", f"---\nname: {name}\n---\nSeep fixture {name}\n")
            if name in legacy:
                shutil.copytree(self.skills / name, self.agent / "skills" / name)
        put(self.catalog, json.dumps({"schema": 1, "domains": [{"id": "old", "skill": "apkseep"}]}))
        put(self.agent / "skills/source-code-audit/SKILL.md", "---\nname: source-code-audit\n---\nThird-party private skill\n")
        put(self.agent / "skills/source-code-audit/private-notes.txt", "keep private notes\n")
        put(self.agent / "SYSTEM.md", "# My global system\nKeep this\n")
        # Unknown old content is retained even inside the historical name list.
        put(self.agent / "skills/webseep/SKILL.md", "unknown old version\n")
        for shell, agent in self.shell_agents():
            with self.subTest(shell=shell):
                before = snapshot(agent)
                preview = self.run_shell(shell, agent, "dry-run")
                self.assertEqual(preview.returncode, 0, preview.stdout + preview.stderr)
                self.assertEqual(snapshot(agent), before)
                self.assertIn("source-code-audit: changed", preview.stdout)
                result = self.run_shell(shell, agent, "yes")
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                self.assertEqual((agent / "skills/source-code-audit/private-notes.txt").read_text(), "keep private notes\n")
                self.assertEqual((agent / "SYSTEM.md").read_text(), "# My global system\nKeep this\n")
                self.assertTrue((agent / "skills/webseep/SKILL.md").exists())
                self.assertFalse((agent / "skills/apkseep").exists())
                self.assertTrue((agent / "runtime/task-normalizer.cjs").exists())

    def test_shell_owned_unmodified_assets_uninstall_and_restore(self):
        self.record()
        deployment.sync_runtime(self.root, self.agent)
        put(self.agent / "SYSTEM.md", "# Personal global system\n")
        for shell, agent in self.shell_agents():
            with self.subTest(shell=shell):
                original = snapshot(agent)
                result = self.run_shell(shell, agent, "yes")
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                for rel in ("skills/new-domain", "skills/safe-domain", "AGENTS.md", "seep-system.md",
                            "extensions/security-audit-interceptor.ts", "runtime/task-normalizer.cjs",
                            deployment.INSTALL_MANIFEST, deployment.MANIFEST):
                    self.assertFalse((agent / rel).exists(), rel)
                self.assertTrue((agent / "SYSTEM.md").exists())
                backup = next(agent.glob("backup-uninstall-*"))
                self.assertTrue((backup / deployment.INSTALL_MANIFEST).exists())
                restored = self.run_shell(shell, agent, restore=backup)
                self.assertEqual(restored.returncode, 0, restored.stdout + restored.stderr)
                for rel, data in original.items():
                    self.assertEqual((agent / rel).read_bytes(), data, rel)

    def test_shell_dry_run_and_keep_options(self):
        self.record()
        deployment.sync_runtime(self.root, self.agent)
        for shell, baseline in self.shell_agents():
            for options in (("dry-run",), ("yes", "keep-skills"), ("yes", "keep-prompts"),
                            ("yes", "keep-skills", "keep-prompts")):
                with self.subTest(shell=shell, options=options):
                    agent = baseline.with_name(baseline.name + "-" + "-".join(options))
                    shutil.copytree(baseline, agent)
                    before = snapshot(agent)
                    result = self.run_shell(shell, agent, *options)
                    self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                    if "dry-run" in options or {"keep-skills", "keep-prompts"}.issubset(options):
                        self.assertEqual(snapshot(agent), before)
                    else:
                        self.assertEqual((agent / "skills/new-domain/SKILL.md").exists(), "keep-skills" in options)
                        self.assertEqual((agent / "AGENTS.md").exists(), "keep-prompts" in options)
                        self.assertEqual((agent / "runtime/task-normalizer.cjs").exists(), "keep-prompts" in options)
                        self.assertTrue((agent / deployment.INSTALL_MANIFEST).exists())

    def test_shell_modified_skills_entries_and_runtime_are_preserved(self):
        self.record()
        deployment.sync_runtime(self.root, self.agent)
        put(self.agent / "skills/new-domain/private-note.md", "extra user file\n")
        put(self.agent / "skills/safe-domain/scripts/probe.py", "modified user script\n")
        for target, _ in fixtures.ENTRY_FIXTURES.values():
            put(self.agent / target, "user entry replacement\n")
        put(self.agent / "runtime/task-normalizer.cjs", "user runtime replacement\n")
        for shell, agent in self.shell_agents():
            with self.subTest(shell=shell):
                result = self.run_shell(shell, agent, "yes")
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                self.assertIn("changed file set or content", result.stdout)
                self.assertIn("task-normalizer.cjs: modified", result.stdout)
                self.assertTrue((agent / "skills/new-domain/private-note.md").exists())
                self.assertTrue((agent / "skills/safe-domain/scripts/probe.py").exists())
                for target, _ in fixtures.ENTRY_FIXTURES.values():
                    self.assertEqual((agent / target).read_text(), "user entry replacement\n")
                self.assertEqual((agent / "runtime/task-normalizer.cjs").read_text(), "user runtime replacement\n")
                self.assertFalse((agent / "runtime/domain-catalog.json").exists())
                self.assertTrue((agent / deployment.INSTALL_MANIFEST).exists())
                self.assertEqual(set(deployment.read_manifest(agent)), {"task-normalizer.cjs"})

    def test_shell_generic_backup_failure_stops_before_owned_deletions(self):
        self.record()
        deployment.sync_runtime(self.root, self.agent)
        put(self.agent / "mcp.json", json.dumps({"mcpServers": {"seep": {"args": ["seep_mcp_server.py"]}}}))
        for shell, agent in self.shell_agents():
            with self.subTest(shell=shell):
                before = snapshot(agent)
                result = self.run_shell(shell, agent, "yes", fail_copy=True)
                self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
                self.assertEqual(snapshot(agent), before)

    def test_shell_owned_backup_failure_stops_before_any_deletion(self):
        self.record()
        deployment.sync_runtime(self.root, self.agent)
        for shell, agent in self.shell_agents():
            with self.subTest(shell=shell):
                put(agent / "backup-uninstall-20000101-000000/skills", "block backup directory creation")
                before = snapshot(agent)
                result = self.run_shell(shell, agent, "yes", fixed_date=True)
                self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
                self.assertEqual(snapshot(agent), before)


if __name__ == "__main__":
    unittest.main()
