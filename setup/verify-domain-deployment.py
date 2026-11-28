#!/usr/bin/env python3
"""Offline Pi deployment verification and managed runtime lifecycle (stdlib only).

Default: verify an actual agent directory. --repo-only checks source structure only.
Skills follow the installers: skip update, flatten safe-skills, retain all files.
The Pi extension, system prompt and AGENTS.md must match their source files.
Unrelated installed skills/runtime files are preserved. Runtime ownership is recorded
outside runtime so that uninstall never recursively removes the shared directory.
"""
from __future__ import annotations

import argparse
from datetime import datetime
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import sys
import tempfile

MANIFEST = ".seep-runtime-manifest.json"
INSTALL_MANIFEST = ".seep-install-manifest.json"
# git show 811371af23dd34b8e2056180f4ba4e9418556df2:Tool/prompts/SYSTEM.md
# SHA-256 of the complete bytes after removing one UTF-8 BOM and normalizing CRLF/CR to LF.
LEGACY_SYSTEM_SHA256 = "29097722d0056893b20447b8d854132b19b024ba655d6af861b5a9b13caf6309"
RUNTIME = "Tool/prompts/runtime"
REQUIRED_RUNTIME = ("task-normalizer.cjs", "domain-catalog.json")
ENTRY_FILES = {
    "Tool/prompts/extensions/security-audit-interceptor.ts": "extensions/security-audit-interceptor.ts",
    "Tool/prompts/SYSTEM.md": "seep-system.md",
    "Tool/prompts/AGENTS.md": "AGENTS.md",
}


class DeploymentError(ValueError):
    pass


def read_stable(path):
    before = path.stat()
    data = path.read_bytes()
    after = path.stat()
    signature = lambda s: (s.st_size, s.st_mtime_ns, s.st_ctime_ns, s.st_ino)
    if signature(before) != signature(after):
        raise DeploymentError(f"file changed during verification: {path}")
    return data, signature(after)


def tree_files(directory):
    if not directory.is_dir() or directory.is_symlink():
        raise DeploymentError(f"missing directory or unsupported symlink: {directory}")
    result = {}
    folded = set()
    for path in sorted(directory.rglob("*")):
        if path.is_symlink():
            raise DeploymentError(f"unsupported symlink: {path}")
        if not path.is_file():
            continue
        rel = path.relative_to(directory).as_posix()
        if rel.casefold() in folded:
            raise DeploymentError(f"duplicate file path: {path}")
        folded.add(rel.casefold())
        data, signature = read_stable(path)
        result[rel] = (hashlib.sha256(data).hexdigest(), signature)
    return result


def skill_name(path):
    data, _ = read_stable(path)
    if data.startswith(b"\xef\xbb\xbf"):
        raise DeploymentError(f"SKILL.md has UTF-8 BOM: {path}")
    text = data.decode("utf-8")
    match = re.match(r"\A---\s*\r?\n(.*?)\r?\n---(?:\s|$)", text, re.S)
    name = re.search(r"^name:\s*([^\r\n]+)", match.group(1), re.M) if match else None
    if not name:
        raise DeploymentError(f"missing skill frontmatter name: {path}")
    return name.group(1).strip().strip("\"'")


def source_inventory(root):
    base = root / "Tool/skill"
    if not base.is_dir():
        raise DeploymentError(f"missing skill source: {base}")
    candidates = []
    for path in sorted(base.iterdir()):
        if not path.is_dir() or path.name == "update":
            continue
        if path.name == "safe-skills":
            candidates.extend(p for p in sorted(path.iterdir()) if p.is_dir())
        else:
            candidates.append(path)
    skills, names, snapshot = {}, {}, {}
    for path in candidates:
        key = path.name.casefold()
        if key in skills:
            raise DeploymentError(f"duplicate flattened skill directory: {path.name}")
        name = skill_name(path / "SKILL.md")
        if not name or name.casefold() in names:
            raise DeploymentError(f"duplicate or empty skill name: {name} ({path})")
        names[name.casefold()] = path.name
        files = tree_files(path)
        skills[key] = {"directory": path.name, "name": name, "files": files}
        snapshot.update({(path.relative_to(root) / rel).as_posix(): value for rel, value in files.items()})
    if not skills:
        raise DeploymentError("no installable skills discovered")
    runtime = tree_files(root / RUNTIME)
    for required in REQUIRED_RUNTIME:
        if required not in runtime:
            raise DeploymentError(f"missing canonical runtime: {RUNTIME}/{required}")
    snapshot.update({f"{RUNTIME}/{rel}": value for rel, value in runtime.items()})
    entry_files = {}
    for source, target in ENTRY_FILES.items():
        path = root / source
        if not path.is_file() or path.is_symlink():
            raise DeploymentError(f"missing entry source file or unsupported symlink: {path}")
        data, signature = read_stable(path)
        value = (hashlib.sha256(data).hexdigest(), signature)
        entry_files[target] = value
        snapshot[source] = value
    catalog = json.loads((root / RUNTIME / "domain-catalog.json").read_text(encoding="utf-8-sig"))
    if not isinstance(catalog, dict) or catalog.get("schema") != 1 or not isinstance(catalog.get("domains"), list):
        raise DeploymentError("catalog must have schema:1 and domains:[...]")
    if not catalog["domains"]:
        raise DeploymentError("catalog domains is empty")
    ids = set()
    for domain in catalog["domains"]:
        if not isinstance(domain, dict):
            raise DeploymentError("catalog domain must be an object")
        domain_id, target = domain.get("id"), domain.get("skill")
        if not isinstance(domain_id, str) or not domain_id or domain_id.casefold() in ids:
            raise DeploymentError(f"duplicate or invalid catalog id: {domain_id}")
        ids.add(domain_id.casefold())
        # Older catalogs use source-relative safe-skills/<name>; installation
        # flattens exactly that one container, never arbitrary path components.
        flattened = target.removeprefix("safe-skills/") if isinstance(target, str) else ""
        if not flattened or "/" in flattened or "\\" in flattened or flattened.casefold() not in skills:
            raise DeploymentError(f"catalog skill not found in flattened installation: {target}")
        actual = skills[flattened.casefold()]
        if flattened != actual["directory"] or flattened != actual["name"]:
            raise DeploymentError(f"catalog skill must match directory and frontmatter: {target}")
    return {"skills": skills, "runtime": runtime, "entry_files": entry_files,
            "snapshot": snapshot, "domains": len(ids)}


def assert_source_unchanged(root, inventory):
    if source_inventory(root) != inventory:
        raise DeploymentError("source changed during verification; retry after migration finishes")


def compare_tree(expected, directory, label, errors, allow_extra=False):
    try:
        actual = tree_files(directory)
    except (OSError, DeploymentError) as exc:
        errors.append(str(exc))
        return
    for rel, value in expected.items():
        if rel not in actual:
            errors.append(f"missing {label}/{rel}")
        elif actual[rel][0] != value[0]:
            errors.append(f"hash mismatch {label}/{rel}")
    if not allow_extra:
        errors.extend(f"stale file {label}/{rel}" for rel in sorted(actual.keys() - expected.keys()))


def verify(root, agent=None):
    inventory = source_inventory(root)
    errors = []
    if agent is not None:
        skills_dir = agent / "skills"
        for skill in inventory["skills"].values():
            name = skill["directory"]
            compare_tree(skill["files"], skills_dir / name, f"skills/{name}", errors)
        # Include user skills in duplicate-name detection, without requiring them
        # to be managed by this repository. Nested legacy installs are visible too.
        seen, directories = {}, {}
        for md in sorted(skills_dir.rglob("SKILL.md")):
            directory_name = md.parent.name.casefold()
            if directory_name in directories:
                errors.append(f"duplicate deployed skill directory: {directory_name}: {directories[directory_name]} and {md.parent}")
            directories[directory_name] = str(md.parent)
            try:
                name = skill_name(md).casefold()
            except (OSError, ValueError):
                continue  # managed SKILL.md integrity is checked above
            if name in seen:
                errors.append(f"duplicate deployed skill name: {name}: {seen[name]} and {md}")
            seen[name] = str(md)
        compare_tree(inventory["runtime"], agent / "runtime", "runtime", errors, allow_extra=True)
        for rel, value in inventory["entry_files"].items():
            path = agent / rel
            try:
                if path.is_symlink():
                    raise DeploymentError(f"unsupported symlink: {path}")
                if not path.is_file():
                    errors.append(f"missing {rel}")
                    continue
                data, _ = read_stable(path)
                if hashlib.sha256(data).hexdigest() != value[0]:
                    errors.append(f"hash mismatch {rel}")
            except (OSError, DeploymentError) as exc:
                errors.append(str(exc))
        managed = read_manifest(agent)
        errors.extend(f"stale managed runtime file: {rel}" for rel in managed if rel not in inventory["runtime"] and (agent / "runtime" / rel).exists())
    assert_source_unchanged(root, inventory)
    return inventory, errors


def atomic_json(path, data):
    if path.is_symlink():
        raise DeploymentError(f"unsupported manifest symlink: {path}")
    fd, name = tempfile.mkstemp(prefix=path.name + ".", suffix=".tmp", dir=path.parent)
    temp = Path(name)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as stream:
            json.dump(data, stream, indent=2, ensure_ascii=False)
            stream.write("\n")
        temp.replace(path)
    finally:
        temp.unlink(missing_ok=True)


def hashes(files):
    return {rel: value[0] for rel, value in files.items()}


def record_install(root, agent):
    inventory, errors = verify(root, agent)
    if not errors:
        atomic_json(agent / INSTALL_MANIFEST, {
            "schema": 1,
            "skills": {s["directory"]: hashes(s["files"]) for s in inventory["skills"].values()},
            "entry_files": hashes(inventory["entry_files"]),
        })
    return inventory, errors


def install_relative_path(rel):
    if not isinstance(rel, str):
        raise DeploymentError(f"invalid install manifest path: {rel}")
    path = PurePosixPath(rel)
    if (not rel or path.is_absolute() or ".." in path.parts
            or "\\" in rel or ":" in rel or path.as_posix() != rel
            or any(ord(c) < 32 for c in rel)):
        raise DeploymentError(f"invalid install manifest path: {rel}")
    return path


def safe_install_path(agent, rel):
    path = install_relative_path(rel)
    target = agent / rel
    if not target.resolve().is_relative_to(agent.resolve()):
        raise DeploymentError(f"install path escapes agent directory: {target}")
    current = agent
    for part in path.parts:
        current = current / part
        if current.is_symlink():
            raise DeploymentError(f"unsupported symlink: {current}")
    return target


def read_install_manifest(agent):
    path = agent / INSTALL_MANIFEST
    if not path.exists() and not path.is_symlink():
        return None
    if path.is_symlink():
        raise DeploymentError(f"unsupported manifest symlink: {path}")
    data = json.loads(path.read_text(encoding="utf-8"))
    if (not isinstance(data, dict) or data.get("schema") != 1
            or not isinstance(data.get("skills"), dict) or not isinstance(data.get("entry_files"), dict)):
        raise DeploymentError(f"invalid install ownership manifest: {path}")
    folded = set()
    for name, files in data["skills"].items():
        if (not name or PurePosixPath(name).name != name or name in (".", "..")
                or name.casefold() in folded or not isinstance(files, dict) or "SKILL.md" not in files):
            raise DeploymentError(f"invalid installed skill: {name}")
        folded.add(name.casefold())
        install_relative_path(name)
        for rel, digest in files.items():
            install_relative_path(rel)
            if not isinstance(digest, str) or not re.fullmatch(r"[0-9a-f]{64}", digest):
                raise DeploymentError(f"invalid installed skill digest: {name}/{rel}")
    for rel, digest in data["entry_files"].items():
        if rel not in ENTRY_FILES.values() or not isinstance(digest, str) or not re.fullmatch(r"[0-9a-f]{64}", digest):
            raise DeploymentError(f"invalid installed entry: {rel}")
    return data


def file_matches(path, digest):
    return path.is_file() and not path.is_symlink() and hashlib.sha256(read_stable(path)[0]).hexdigest() == digest


def system_fingerprint(data):
    normalized = data.removeprefix(b"\xef\xbb\xbf").replace(b"\r\n", b"\n").replace(b"\r", b"\n")
    return hashlib.sha256(normalized).hexdigest()


def legacy_system_owned(root, agent):
    path = safe_install_path(agent, "SYSTEM.md")
    if not path.exists():
        return False, "SYSTEM.md is absent"
    if not path.is_file():
        raise DeploymentError("SYSTEM.md is not a regular file")
    digest = system_fingerprint(read_stable(path)[0])
    if digest == LEGACY_SYSTEM_SHA256:
        return True, "complete content matches Seep baseline 811371a"
    canonical = root / "Tool/prompts/SYSTEM.md"
    if canonical.is_symlink() or not canonical.is_file():
        raise DeploymentError(f"missing canonical system source or unsupported symlink: {canonical}")
    if digest == system_fingerprint(read_stable(canonical)[0]):
        return True, "complete content matches current canonical Seep system prompt"
    return False, "unknown or modified SYSTEM.md; complete content does not match Seep"


def runtime_selection(agent, preserved):
    selected = []
    for rel, digest in read_manifest(agent).items():
        target = safe_runtime_path(agent, rel)
        if file_matches(target, digest):
            selected.append(rel)
        elif target.exists() or target.is_symlink():
            preserved.append(f"runtime/{rel}: modified or unsupported file")
    return selected


def check_install(root, agent):
    """Read-only guard: stop before replacing malformed or locally changed data."""
    inventory = source_inventory(root)
    receipt = read_install_manifest(agent)
    errors = []
    for rel, field, kind in (("mcp.json", "mcpServers", dict), ("settings.json", "packages", list)):
        path = safe_install_path(agent, rel)
        if not path.exists():
            continue
        try:
            data = json.loads(read_stable(path)[0].decode("utf-8-sig"))
            if not isinstance(data, dict) or (field in data and not isinstance(data[field], kind)):
                raise DeploymentError(f"invalid {rel} structure")
        except (OSError, ValueError) as exc:
            errors.append(f"{rel}: invalid configuration; kept in place: {exc}")
    for skill in inventory["skills"].values():
        rel = f"skills/{skill['directory']}"
        try:
            target = safe_install_path(agent, rel)
            if not target.exists():
                continue
            actual = hashes(tree_files(target))
            previous = receipt["skills"].get(skill["directory"]) if receipt else None
            if actual != hashes(skill["files"]) and actual != previous:
                errors.append(f"{rel}: modified or unknown content; kept in place")
        except (OSError, ValueError) as exc:
            errors.append(f"{rel}: kept in place: {exc}")
    entries = dict(inventory["entry_files"])
    for source in (root / "Tool/prompts/extensions").glob("*.ts"):
        entries[f"extensions/{source.name}"] = (hashlib.sha256(read_stable(source)[0]).hexdigest(), None)
    runtime = read_manifest(agent)
    previous_entries = receipt["entry_files"] if receipt else {}
    for rel, value in {**entries, **{f"runtime/{p}": v for p, v in inventory["runtime"].items()}}.items():
        try:
            target = safe_install_path(agent, rel)
            if not target.exists():
                continue
            previous = (runtime.get(rel.removeprefix("runtime/")) if rel.startswith("runtime/")
                        else previous_entries.get(rel))
            if not file_matches(target, value[0]) and not (previous and file_matches(target, previous)):
                errors.append(f"{rel}: modified or unknown content; kept in place")
        except (OSError, ValueError) as exc:
            errors.append(f"{rel}: kept in place: {exc}")
    assert_source_unchanged(root, inventory)
    return errors


def uninstall_plan(root, agent, keep_skills=False, keep_prompts=False):
    receipt = read_install_manifest(agent)
    preserved = []
    if receipt is None:
        try:
            inventory = source_inventory(root)
            expected_skills = {s["directory"]: hashes(s["files"]) for s in inventory["skills"].values()}
            expected_entries = hashes(inventory["entry_files"])
            assert_source_unchanged(root, inventory)
        except (OSError, ValueError, TypeError) as exc:
            expected_skills, expected_entries = {}, {}
            preserved.append(f"legacy source unavailable; unknown assets retained: {exc}")
    else:
        expected_skills, expected_entries = receipt["skills"], receipt["entry_files"]
    skills, entries = [], []
    skills_dir = agent / "skills"
    if skills_dir.is_symlink():
        preserved.append("skills: unsupported symlink")
    elif skills_dir.is_dir():
        for path in sorted(skills_dir.iterdir()):
            if not path.is_dir() and not path.is_symlink():
                continue
            label = f"skills/{path.name}"
            try:
                expected = expected_skills.get(path.name)
                if keep_skills:
                    preserved.append(f"{label}: KeepSkills")
                elif expected is None:
                    preserved.append(f"{label}: no ownership evidence")
                elif hashes(tree_files(safe_install_path(agent, label))) == expected:
                    skills.append(path.name)
                else:
                    preserved.append(f"{label}: changed file set or content")
            except (OSError, DeploymentError) as exc:
                preserved.append(f"{label}: {exc}")
    for rel in (*ENTRY_FILES.values(), "SYSTEM.md"):
        path = agent / rel
        if not path.exists() and not path.is_symlink():
            continue
        try:
            path = safe_install_path(agent, rel)
            if keep_prompts:
                preserved.append(f"{rel}: KeepPrompts")
            elif rel == "SYSTEM.md":
                owned, reason = legacy_system_owned(root, agent)
                if owned:
                    entries.append(rel)
                else:
                    preserved.append(f"{rel}: {reason}")
            elif rel in expected_entries and file_matches(path, expected_entries[rel]):
                entries.append(rel)
            else:
                preserved.append(f"{rel}: modified or no ownership evidence")
        except (OSError, ValueError) as exc:
            preserved.append(f"{rel}: {exc}")
    runtime = [] if keep_prompts else runtime_selection(agent, preserved)
    return {"skills": skills, "entry_files": entries, "runtime_files": runtime, "preserved": preserved}


def uninstall_owned(root, agent, backup=None, keep_skills=False, keep_prompts=False):
    plan = uninstall_plan(root, agent, keep_skills, keep_prompts)
    if backup is None:
        backup = agent / ("backup-uninstall-" + datetime.now().strftime("%Y%m%d-%H%M%S-%f"))
    targets = [safe_install_path(agent, f"skills/{name}") for name in plan["skills"]]
    targets += [safe_install_path(agent, rel) for rel in plan["entry_files"]]
    metadata = [agent / INSTALL_MANIFEST] if targets else []
    if plan["runtime_files"]:
        metadata.append(agent / MANIFEST)
    # Back up every selected asset before the first removal, including runtime.
    backup_files(agent, targets + metadata + [safe_runtime_path(agent, rel) for rel in plan["runtime_files"]], backup)
    if uninstall_plan(root, agent, keep_skills, keep_prompts) != plan:
        raise DeploymentError("ownership plan changed during backup; no files removed")
    if plan["runtime_files"]:
        uninstall_runtime(agent, backup, preserved=[])
    for target in targets:
        if target.is_dir():
            shutil.rmtree(target)
        else:
            target.unlink()
    receipt = read_install_manifest(agent)
    if receipt is not None and targets:
        for name in plan["skills"]:
            receipt["skills"].pop(name, None)
        for rel in plan["entry_files"]:
            receipt["entry_files"].pop(rel, None)
        if receipt["skills"] or receipt["entry_files"]:
            atomic_json(agent / INSTALL_MANIFEST, receipt)
        else:
            (agent / INSTALL_MANIFEST).unlink()
    return plan


def safe_runtime_path(agent, rel):
    path = PurePosixPath(rel)
    if not rel or path.is_absolute() or ".." in path.parts or "\\" in rel or ":" in rel or path.as_posix() != rel:
        raise DeploymentError(f"invalid runtime manifest path: {rel}")
    target = agent / "runtime" / rel
    if not target.resolve().is_relative_to((agent / "runtime").resolve()) or (agent / "runtime").is_symlink():
        raise DeploymentError(f"runtime path escapes managed directory: {target}")
    for parent in target.parents:
        if parent == agent:
            break
        if parent.is_symlink():
            raise DeploymentError(f"unsupported runtime symlink: {parent}")
    return target


def read_manifest(agent):
    path = agent / MANIFEST
    if not path.exists():
        return {}
    if path.is_symlink():
        raise DeploymentError(f"unsupported manifest symlink: {path}")
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("schema") != 1 or not isinstance(data.get("files"), dict):
        raise DeploymentError(f"invalid runtime ownership manifest: {path}")
    for rel, digest in data["files"].items():
        safe_runtime_path(agent, rel)
        if not isinstance(digest, str) or not re.fullmatch(r"[0-9a-f]{64}", digest):
            raise DeploymentError(f"invalid runtime digest: {rel}")
    return data["files"]


def backup_files(agent, paths, backup):
    for source in paths:
        if source.is_dir():
            target = backup / source.relative_to(agent)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(source, target, dirs_exist_ok=True)
        elif source.is_file():
            target = backup / source.relative_to(agent)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)  # failure aborts before any removal


def sync_runtime(root, agent, preserved=None):
    inventory = source_inventory(root)
    previous = read_manifest(agent)
    paths = set(previous) | set(inventory["runtime"])
    targets = [safe_runtime_path(agent, rel) for rel in sorted(paths)]
    backup = agent / ("backup-runtime-" + datetime.now().strftime("%Y%m%d-%H%M%S-%f"))
    backup_files(agent, targets + [agent / MANIFEST], backup)
    assert_source_unchanged(root, inventory)
    for rel in inventory["runtime"]:
        target = safe_runtime_path(agent, rel)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(root / RUNTIME / rel, target)
    preserved = [] if preserved is None else preserved
    for rel in previous.keys() - inventory["runtime"].keys():
        target = safe_runtime_path(agent, rel)
        if file_matches(target, previous[rel]):
            target.unlink()
        elif target.exists() or target.is_symlink():
            preserved.append(f"runtime/{rel}: modified retired file retained")
    errors = []
    compare_tree(inventory["runtime"], agent / "runtime", "runtime", errors, allow_extra=True)
    assert_source_unchanged(root, inventory)
    if errors:
        raise DeploymentError("; ".join(errors))
    data = {"schema": 1, "files": {rel: value[0] for rel, value in inventory["runtime"].items()}}
    atomic_json(agent / MANIFEST, data)
    return len(data["files"])


def uninstall_runtime(agent, backup=None, dry_run=False, preserved=None):
    preserved = [] if preserved is None else preserved
    managed = read_manifest(agent)
    selected = runtime_selection(agent, preserved)
    targets = [safe_runtime_path(agent, rel) for rel in selected]
    if dry_run:
        return len(targets)
    if not (agent / MANIFEST).exists():
        return 0  # no ownership evidence: leave everything alone
    if backup is None:
        backup = agent / ("backup-uninstall-" + datetime.now().strftime("%Y%m%d-%H%M%S-%f"))
    backup_files(agent, targets + [agent / MANIFEST], backup)
    if runtime_selection(agent, []) != selected:
        raise DeploymentError("runtime changed during backup; no files removed")
    for target in targets:
        target.unlink()
    remaining = {rel: digest for rel, digest in managed.items()
                 if rel not in selected and (agent / "runtime" / rel).exists()}
    if remaining:
        atomic_json(agent / MANIFEST, {"schema": 1, "files": remaining})
    else:
        (agent / MANIFEST).unlink()
    return len(targets)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    ap.add_argument("--agent-dir", type=Path, default=Path(os.environ.get("SEEP_AGENT_DIR") or Path.home() / ".pi/agent"))
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--repo-only", action="store_true", help="source structure only; NOT host deployment verification")
    mode.add_argument("--check-install", action="store_true", help="read-only installer guard: reject invalid config or locally changed targets")
    mode.add_argument("--sync-runtime", action="store_true", help="installer: copy runtime and record ownership")
    mode.add_argument("--uninstall-runtime", action="store_true", help="uninstaller: back up and remove only recorded runtime files")
    mode.add_argument("--legacy-system-owned", action="store_true", help="predicate: 0=complete known Seep SYSTEM.md, 1=preserve, 2=error")
    mode.add_argument("--record-install", action="store_true", help="verify the complete host deployment, then atomically record ownership")
    mode.add_argument("--uninstall-plan", action="store_true", help="preview ownership-based skill, entry and runtime removal")
    mode.add_argument("--uninstall-owned", action="store_true", help="back up and remove unchanged owned skills, entries and runtime")
    ap.add_argument("--keep-skills", action="store_true")
    ap.add_argument("--keep-prompts", action="store_true")
    ap.add_argument("--backup-dir", type=Path)
    ap.add_argument("--dry-run", action="store_true", help="only with an uninstall mode")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    if (args.backup_dir or args.dry_run) and not (args.uninstall_runtime or args.uninstall_owned):
        ap.error("--backup-dir and --dry-run require --uninstall-runtime or --uninstall-owned")
    if (args.keep_skills or args.keep_prompts) and not (args.uninstall_plan or args.uninstall_owned):
        ap.error("--keep-skills and --keep-prompts require --uninstall-plan or --uninstall-owned")
    root, agent = args.root.resolve(), args.agent_dir.resolve()
    label = "repository structure only (not host verification)" if args.repo_only else "Pi host deployment"
    if args.legacy_system_owned:
        label = "legacy system ownership"
    try:
        preserved = []
        if args.legacy_system_owned:
            owned, reason = legacy_system_owned(root, agent)
            result = {"ok": owned, "owned": owned, "mode": label, "reason": reason}
        elif args.check_install:
            errors = check_install(root, agent)
            result = {"ok": not errors, "mode": "install preflight", "errors": errors}
        elif args.sync_runtime:
            count = sync_runtime(root, agent, preserved)
            result = {"ok": True, "mode": "runtime sync", "files": count, "preserved": preserved}
        elif args.uninstall_runtime:
            count = uninstall_runtime(agent, args.backup_dir, args.dry_run, preserved)
            result = {"ok": True, "mode": "runtime uninstall preview" if args.dry_run else "runtime uninstall",
                      "files": count, "preserved": preserved}
        elif args.uninstall_plan or args.uninstall_owned:
            if args.uninstall_owned and not args.dry_run:
                plan = uninstall_owned(root, agent, args.backup_dir, args.keep_skills, args.keep_prompts)
            else:
                plan = uninstall_plan(root, agent, args.keep_skills, args.keep_prompts)
            result = {"ok": True, "mode": "ownership uninstall" if args.uninstall_owned and not args.dry_run else "ownership uninstall preview", **plan}
        else:
            inventory, errors = (record_install(root, agent) if args.record_install
                                 else verify(root, None if args.repo_only else agent))
            result = {"ok": not errors, "mode": label, "root": str(root), "agent_dir": None if args.repo_only else str(agent),
                      "skills": len(inventory["skills"]), "domains": inventory["domains"],
                      "skill_files": sum(len(s["files"]) for s in inventory["skills"].values()),
                      "runtime_files": len(inventory["runtime"]), "entry_files": len(inventory["entry_files"]),
                      "errors": errors}
            if args.record_install and not errors:
                result["install_manifest"] = str(agent / INSTALL_MANIFEST)
    except (OSError, ValueError, TypeError) as exc:
        result = {"ok": False, "mode": label, "errors": [str(exc)]}
        if args.legacy_system_owned:
            result["owned"] = False
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(("[PASS] " if result["ok"] else "[FAIL] ") + result["mode"])
        if "reason" in result:
            print(f"  {result['reason']}")
        for key in ("skills", "domains", "skill_files", "runtime_files", "entry_files", "files"):
            if key in result:
                print(f"  {key}: {result[key]}")
        if "install_manifest" in result:
            print(f"  install_manifest: {result['install_manifest']}")
        for message in result.get("preserved", []):
            print(f"  preserved: {message}")
        for error in result.get("errors", []):
            print(f"  {error}")
    if args.legacy_system_owned and result.get("errors"):
        return 2
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
