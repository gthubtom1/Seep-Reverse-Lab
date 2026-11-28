#!/usr/bin/env python3
"""Deployment regressions: isolated fixture repositories/agents; no host install."""
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

HERE = Path(__file__).resolve().parent
SCRIPT = HERE / "verify-domain-deployment.py"
spec = importlib.util.spec_from_file_location("deployment", SCRIPT)
deployment = importlib.util.module_from_spec(spec)
spec.loader.exec_module(deployment)

ENTRY_FIXTURES = {
    "Tool/prompts/extensions/security-audit-interceptor.ts": (
        "extensions/security-audit-interceptor.ts",
        "export default function securityAuditInterceptor(pi: any) {\n"
        "  pi.on('session_start', () => {});\n}\n",
    ),
    "Tool/prompts/SYSTEM.md": (
        "seep-system.md", "# Seep system\nUse domain routing in active lab sessions.\n",
    ),
    "Tool/prompts/AGENTS.md": (
        "AGENTS.md", "# AGENTS\nLab mode is off by default in each new session.\n",
    ),
}


def put(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


class DeploymentTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="seep-deployment-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "repo with spaces"
        self.agent = Path(self.temp.name) / "isolated agent"
        self.skills = self.root / "Tool/skill"
        for rel, name in (("new-domain", "new-domain"), ("safe-skills/safe-domain", "safe-domain")):
            directory = self.skills / rel
            put(directory / "SKILL.md", f"---\nname: {name}\ndescription: fixture\n---\nfixture\n")
            put(directory / "references/new/note.md", "new reference\n")
            put(directory / "scripts/probe.py", "print('offline')\n")
            put(directory / ".hidden", "included\n")
        put(self.skills / "update/ignored.txt", "not an installable skill")
        runtime = self.root / deployment.RUNTIME
        put(runtime / "task-normalizer.cjs", "module.exports = {};\n")
        put(runtime / "nested/extra.json", "{}\n")
        self.catalog = runtime / "domain-catalog.json"
        put(self.catalog, json.dumps({"schema": 1, "domains": [
            {"id": "new", "name": "new", "skill": "new-domain", "title": "fixture", "family": "review", "keywords": [], "source": "fixture"},
            {"id": "safe", "name": "safe", "skill": "safe-domain", "title": "fixture", "family": "review", "keywords": [], "source": "fixture"}]}))
        for source, (_, content) in ENTRY_FIXTURES.items():
            put(self.root / source, content)
        self.copy_deployment()

    def copy_deployment(self):
        for rel in ("new-domain", "safe-skills/safe-domain"):
            shutil.copytree(self.skills / rel, self.agent / "skills" / Path(rel).name, dirs_exist_ok=True)
        shutil.copytree(self.root / deployment.RUNTIME, self.agent / "runtime", dirs_exist_ok=True)
        for source, (target, _) in ENTRY_FIXTURES.items():
            destination = self.agent / target
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(self.root / source, destination)

    def cli(self, *args, env=None):
        result = subprocess.run([sys.executable, str(SCRIPT), "--root", str(self.root),
                                 "--agent-dir", str(self.agent), "--json", *args],
                                capture_output=True, text=True, encoding="utf-8", env=env)
        return result.returncode, json.loads(result.stdout)

    def test_complete_copy_passes_with_all_files_and_flattened_catalog(self):
        code, result = self.cli()
        self.assertEqual(code, 0, result)
        self.assertEqual(result["skills"], 2)
        self.assertEqual(result["domains"], 2)
        self.assertEqual(result["skill_files"], 8)
        self.assertEqual(result["runtime_files"], 3)
        self.assertEqual(result["entry_files"], 3)

    def assert_entry_failure(self, target, stale=False):
        path = self.agent / target
        if stale:
            put(path, "old entry version\n")
        else:
            path.unlink()
        before = {p.relative_to(self.agent): p.read_bytes() for p in self.agent.rglob("*") if p.is_file()}
        code, result = self.cli()
        self.assertEqual(code, 1, result)
        self.assertFalse(result["ok"])
        self.assertEqual(result["skills"], 2)
        self.assertEqual(result["runtime_files"], 3)
        self.assertEqual(result["entry_files"], 3)
        self.assertEqual(result["errors"], [f"{'hash mismatch' if stale else 'missing'} {target}"])
        after = {p.relative_to(self.agent): p.read_bytes() for p in self.agent.rglob("*") if p.is_file()}
        self.assertEqual(before, after)

    def test_missing_extension_fails(self):
        self.assert_entry_failure("extensions/security-audit-interceptor.ts")

    def test_stale_extension_fails(self):
        self.assert_entry_failure("extensions/security-audit-interceptor.ts", stale=True)

    def test_missing_system_prompt_fails(self):
        self.assert_entry_failure("seep-system.md")

    def test_stale_system_prompt_fails(self):
        self.assert_entry_failure("seep-system.md", stale=True)

    def test_missing_agents_fails(self):
        self.assert_entry_failure("AGENTS.md")

    def test_stale_agents_fails(self):
        self.assert_entry_failure("AGENTS.md", stale=True)

    def test_missing_entry_sources_fail_repo_and_host_verification(self):
        for source, (_, content) in ENTRY_FIXTURES.items():
            with self.subTest(source=source):
                (self.root / source).unlink()
                try:
                    for args in ((), ("--repo-only",)):
                        with self.subTest(args=args):
                            code, result = self.cli(*args)
                            self.assertEqual(code, 1, result)
                            self.assertFalse(result["ok"])
                            self.assertIn("missing entry source file", result["errors"][0])
                            self.assertIn(str(self.root / source), result["errors"][0])
                finally:
                    put(self.root / source, content)

    def test_entry_sources_are_in_snapshot(self):
        inventory = deployment.source_inventory(self.root)
        self.assertEqual(set(inventory["entry_files"]), {target for target, _ in ENTRY_FIXTURES.values()})
        for source, (target, _) in ENTRY_FIXTURES.items():
            self.assertEqual(inventory["snapshot"][source], inventory["entry_files"][target])

    def test_entry_source_mutation_during_comparison_cannot_pass(self):
        original = deployment.compare_tree
        for source, (_, content) in ENTRY_FIXTURES.items():
            for remove in (False, True):
                with self.subTest(source=source, remove=remove):
                    def mutate(*args, **kwargs):
                        original(*args, **kwargs)
                        if remove:
                            (self.root / source).unlink(missing_ok=True)
                        else:
                            put(self.root / source, "changed during verification\n")
                    try:
                        with mock.patch.object(deployment, "compare_tree", side_effect=mutate):
                            with self.assertRaisesRegex(deployment.DeploymentError, "source changed|missing entry source file"):
                                deployment.verify(self.root, self.agent)
                    finally:
                        put(self.root / source, content)

    def test_unrelated_agent_files_are_preserved(self):
        for rel in ("extensions/user.ts", "user-prompt.md", "runtime/user.cjs"):
            put(self.agent / rel, "user data\n")
        before = {p.relative_to(self.agent): p.read_bytes() for p in self.agent.rglob("*") if p.is_file()}
        self.assertEqual(self.cli()[0], 0)
        after = {p.relative_to(self.agent): p.read_bytes() for p in self.agent.rglob("*") if p.is_file()}
        self.assertEqual(before, after)

    def test_deleted_new_reference_fails(self):
        (self.agent / "skills/new-domain/references/new/note.md").unlink()
        code, result = self.cli()
        self.assertEqual(code, 1)
        self.assertTrue(any("missing skills/new-domain/references/new/note.md" in e for e in result["errors"]))

    def test_old_script_and_stale_extra_fail(self):
        put(self.agent / "skills/safe-domain/scripts/probe.py", "old version")
        put(self.agent / "skills/new-domain/references/retired.md", "stale")
        code, result = self.cli()
        self.assertEqual(code, 1)
        self.assertTrue(any("hash mismatch" in e for e in result["errors"]))
        self.assertTrue(any("stale file" in e for e in result["errors"]))

    def test_tampered_runtime_fails(self):
        put(self.agent / "runtime/task-normalizer.cjs", "tampered")
        code, result = self.cli()
        self.assertEqual(code, 1)
        self.assertIn("hash mismatch runtime/task-normalizer.cjs", result["errors"])

    def test_missing_runtime_fails(self):
        (self.agent / "runtime/domain-catalog.json").unlink()
        self.assertEqual(self.cli()[0], 1)

    def test_missing_skill_fails(self):
        shutil.rmtree(self.agent / "skills/safe-domain")
        self.assertEqual(self.cli()[0], 1)

    def test_flattened_source_collision_fails(self):
        shutil.copytree(self.skills / "new-domain", self.skills / "safe-skills/new-domain")
        code, result = self.cli("--repo-only")
        self.assertEqual(code, 1)
        self.assertIn("duplicate flattened", result["errors"][0])

    def test_source_frontmatter_name_collision_fails(self):
        put(self.skills / "safe-skills/safe-domain/SKILL.md", "---\nname: new-domain\n---\n")
        self.assertEqual(self.cli("--repo-only")[0], 1)

    def test_nested_old_deployment_duplicate_fails(self):
        shutil.copytree(self.skills / "safe-skills/safe-domain", self.agent / "skills/safe-skills/safe-domain")
        code, result = self.cli()
        self.assertEqual(code, 1)
        self.assertTrue(any("duplicate deployed" in e for e in result["errors"]))

    def test_catalog_skill_must_exist_in_flat_installation(self):
        data = json.loads(self.catalog.read_text())
        data["domains"][0]["skill"] = "safe-skills/not-installed"
        put(self.catalog, json.dumps(data))
        code, result = self.cli("--repo-only")
        self.assertEqual(code, 1)
        self.assertIn("catalog skill not found", result["errors"][0])

    def test_source_relative_safe_skill_catalog_is_flattened(self):
        data = json.loads(self.catalog.read_text())
        data["domains"][1]["skill"] = "safe-skills/safe-domain"
        put(self.catalog, json.dumps(data))
        self.copy_deployment()
        self.assertEqual(self.cli()[0], 0)

    def test_repo_only_does_not_claim_host_verification(self):
        shutil.rmtree(self.agent)
        code, result = self.cli("--repo-only")
        self.assertEqual(code, 0)
        self.assertIn("not host verification", result["mode"])
        self.assertIsNone(result["agent_dir"])
        self.assertEqual(self.cli()[0], 1)

    def test_env_override_uses_isolated_agent(self):
        env = dict(os.environ, SEEP_AGENT_DIR=str(self.agent))
        result = subprocess.run([sys.executable, str(SCRIPT), "--root", str(self.root), "--json"],
                                capture_output=True, text=True, encoding="utf-8", env=env)
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertEqual(json.loads(result.stdout)["agent_dir"], str(self.agent.resolve()))

    def test_source_mutation_during_comparison_cannot_pass(self):
        original = deployment.compare_tree
        def mutate(*args, **kwargs):
            original(*args, **kwargs)
            put(self.skills / "new-domain/references/new/note.md", "changed during check")
        with mock.patch.object(deployment, "compare_tree", side_effect=mutate):
            with self.assertRaisesRegex(deployment.DeploymentError, "source changed"):
                deployment.verify(self.root, self.agent)

    def test_runtime_sync_upgrade_uninstall_preserves_user_data_and_backs_up(self):
        unrelated = self.agent / "runtime/user/note.txt"
        put(unrelated, "keep user data")
        deployment.sync_runtime(self.root, self.agent)
        put(self.root / deployment.RUNTIME / "later.cjs", "later")
        (self.root / deployment.RUNTIME / "nested/extra.json").unlink()
        deployment.sync_runtime(self.root, self.agent)
        self.assertFalse((self.agent / "runtime/nested/extra.json").exists())
        self.assertTrue((self.agent / "runtime/later.cjs").exists())
        self.assertEqual(deployment.verify(self.root, self.agent)[1], [])
        backup = self.agent / "backup-uninstall-test"
        deployment.uninstall_runtime(self.agent, backup, dry_run=True)
        self.assertTrue((self.agent / "runtime/task-normalizer.cjs").exists())
        deployment.uninstall_runtime(self.agent, backup)
        self.assertEqual(unrelated.read_text(), "keep user data")
        self.assertFalse((self.agent / "runtime/task-normalizer.cjs").exists())
        self.assertTrue((backup / "runtime/later.cjs").exists())
        self.assertTrue((backup / deployment.MANIFEST).exists())
        self.assertTrue(list(self.agent.glob("backup-runtime-*/runtime/nested/extra.json")))

    def test_stale_managed_runtime_fails_until_sync(self):
        deployment.sync_runtime(self.root, self.agent)
        (self.root / deployment.RUNTIME / "nested/extra.json").unlink()
        code, result = self.cli()
        self.assertEqual(code, 1)
        self.assertIn("stale managed runtime file: nested/extra.json", result["errors"])

    def test_skill_bom_fails_source_discovery(self):
        md = self.skills / "new-domain/SKILL.md"
        md.write_bytes(b"\xef\xbb\xbf" + md.read_bytes())
        code, result = self.cli("--repo-only")
        self.assertEqual(code, 1)
        self.assertIn("UTF-8 BOM", result["errors"][0])

    def test_uninstall_without_ownership_never_removes_runtime(self):
        deployment.uninstall_runtime(self.agent)
        self.assertTrue((self.agent / "runtime/task-normalizer.cjs").exists())

    def test_backup_failure_aborts_runtime_removal(self):
        deployment.sync_runtime(self.root, self.agent)
        with mock.patch.object(deployment.shutil, "copy2", side_effect=OSError("backup failed")):
            with self.assertRaises(OSError):
                deployment.uninstall_runtime(self.agent)
        self.assertTrue((self.agent / "runtime/task-normalizer.cjs").exists())
        self.assertTrue((self.agent / deployment.MANIFEST).exists())

    def test_manifest_cannot_escape_runtime(self):
        put(self.agent / deployment.MANIFEST, json.dumps({"schema": 1, "files": {"../auth.json": "a" * 64}}))
        code, result = self.cli("--uninstall-runtime", "--dry-run")
        self.assertEqual(code, 1)
        self.assertIn("invalid runtime manifest path", result["errors"][0])

    def test_verify_wrappers_repo_only_use_explicit_root(self):
        commands = []
        bash = shutil.which("bash")
        if bash:
            commands.append([bash, (HERE / "verify.sh").as_posix(), "--root", self.root.as_posix(), "--repo-only"])
        powershell = shutil.which("powershell") or shutil.which("pwsh")
        if powershell:
            commands.append([powershell, "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(HERE / "verify.ps1"),
                             "-Root", str(self.root), "-RepoOnly"])
        if not commands:
            self.skipTest("no supported verification shell")
        for command in commands:
            with self.subTest(shell=command[0]):
                result = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", errors="replace")
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                self.assertIn("not host verification", result.stdout)
                self.assertNotIn("完备就绪", result.stdout)
        self.assertFalse((self.root / deployment.MANIFEST).exists())

    def test_install_preflight_is_readonly_and_allows_clean_content_without_receipt(self):
        put(self.agent / "skills/personal-only/note.txt", "personal data")
        before = {p.relative_to(self.agent): (p.read_bytes(), p.stat().st_mtime_ns)
                  for p in self.agent.rglob("*") if p.is_file()}
        code, result = self.cli("--check-install")
        self.assertEqual(code, 0, result)
        self.assertEqual(result["mode"], "install preflight")
        self.assertEqual(before, {p.relative_to(self.agent): (p.read_bytes(), p.stat().st_mtime_ns)
                                  for p in self.agent.rglob("*") if p.is_file()})
        fresh = self.agent.parent / "new agent"
        self.assertEqual(deployment.check_install(self.root, fresh), [])
        self.assertFalse(fresh.exists())

    def test_install_preflight_receipts_allow_unchanged_previous_versions(self):
        deployment.sync_runtime(self.root, self.agent)
        self.assertEqual(deployment.record_install(self.root, self.agent)[1], [])
        for rel in ("Tool/skill/new-domain/SKILL.md", "Tool/prompts/AGENTS.md",
                    "Tool/prompts/extensions/security-audit-interceptor.ts",
                    "Tool/prompts/runtime/task-normalizer.cjs"):
            source = self.root / rel
            source.write_bytes(source.read_bytes() + b"\nupdated upstream content\n")
        old_entry = (self.agent / "skills/new-domain/SKILL.md").read_bytes()
        code, result = self.cli("--check-install")
        self.assertEqual(code, 0, result)
        self.assertEqual((self.agent / "skills/new-domain/SKILL.md").read_bytes(), old_entry)

    def test_install_preflight_collects_local_changes_without_writing(self):
        deployment.sync_runtime(self.root, self.agent)
        self.assertEqual(deployment.record_install(self.root, self.agent)[1], [])
        put(self.agent / "skills/new-domain/private-note.md", "personal addition")
        for rel in ("AGENTS.md", "extensions/security-audit-interceptor.ts", "runtime/task-normalizer.cjs"):
            target = self.agent / rel
            target.write_bytes(target.read_bytes() + b"\npersonal change\n")
        put(self.root / "Tool/prompts/extensions/load-system-prompt.ts", "canonical loader")
        put(self.agent / "extensions/load-system-prompt.ts", "personal loader")
        before = {p.relative_to(self.agent): (p.read_bytes(), p.stat().st_mtime_ns)
                  for p in self.agent.rglob("*") if p.is_file()}
        code, result = self.cli("--check-install")
        self.assertEqual(code, 1, result)
        for rel in ("skills/new-domain", "AGENTS.md", "extensions/security-audit-interceptor.ts",
                    "extensions/load-system-prompt.ts", "runtime/task-normalizer.cjs"):
            self.assertTrue(any(error.startswith(rel + ":") for error in result["errors"]), result)
        self.assertEqual(before, {p.relative_to(self.agent): (p.read_bytes(), p.stat().st_mtime_ns)
                                  for p in self.agent.rglob("*") if p.is_file()})

    def test_install_preflight_rejects_invalid_configuration_without_writing(self):
        for rel, contents in (("mcp.json", b'{"mcpServers":'), ("settings.json", b'{"packages":'),
                              ("mcp.json", b'[]'), ("settings.json", b'null'),
                              ("mcp.json", b'{"mcpServers":[]}'), ("settings.json", b'{"packages":{}}'),
                              ("mcp.json", b'{"mcpServers":{},"x":"\xff"}')):
            with self.subTest(path=rel, contents=contents):
                target = self.agent / rel
                target.write_bytes(contents)
                before = {p.relative_to(self.agent): (p.read_bytes(), p.stat().st_mtime_ns)
                          for p in self.agent.rglob("*") if p.is_file()}
                code, result = self.cli("--check-install")
                self.assertEqual(code, 1, result)
                self.assertTrue(any(error.startswith(rel + ":") for error in result["errors"]), result)
                self.assertEqual(before, {p.relative_to(self.agent): (p.read_bytes(), p.stat().st_mtime_ns)
                                          for p in self.agent.rglob("*") if p.is_file()})
                target.unlink()

    def test_dsh_registration_remains_dynamic_and_runtime_is_required(self):
        spec = importlib.util.spec_from_file_location("verify_dsh_fixture", HERE / "verify-dsh.py")
        dsh = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(dsh)
        dsh.ROOT = str(self.root)
        status = {"skillsEnabled": True, "mounted": {"skills": True},
                  "skills": {"names": ["new-domain", "safe-domain", "user-skill"]}}
        rep = dsh.Report()
        dsh.check_skills(rep, status)
        self.assertTrue(all(item["ok"] for item in rep.items), rep.items)
        status["skills"]["names"].remove("new-domain")
        (self.root / deployment.RUNTIME / "task-normalizer.cjs").unlink()
        rep = dsh.Report()
        dsh.check_skills(rep, status)
        self.assertTrue({"F1", "F2", "F4"}.issubset({item["key"] for item in rep.items if not item["ok"]}))


if __name__ == "__main__":
    unittest.main()
