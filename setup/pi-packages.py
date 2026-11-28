#!/usr/bin/env python3
"""Add shared Pi package defaults without removing or rewriting user entries."""
import argparse
from datetime import datetime
import json
import os
from pathlib import Path
import shutil
import tempfile


def package_identity(entry):
    source = entry if isinstance(entry, str) else entry.get("source") if isinstance(entry, dict) else None
    if not isinstance(source, str) or not source:
        raise ValueError("Each package must be a source string or an object with a source string")
    if source.startswith("npm:"):
        name = source[4:]
        # A scoped name's first @ belongs to its scope, a later @ pins a version.
        version_at = name.find("@", 1)
        if version_at != -1:
            name = name[:version_at]
        return "npm:" + name
    return source


def merge_packages(settings, defaults):
    if not isinstance(settings, dict) or not isinstance(settings.get("packages", []), list):
        raise ValueError("settings must be an object with a packages array")
    if not isinstance(defaults, list) or not defaults:
        raise ValueError("defaults must be a non-empty array")
    packages = list(settings.get("packages", []))
    identities = {package_identity(entry) for entry in packages}
    added = []
    for entry in defaults:
        identity = package_identity(entry)
        if identity not in identities:
            packages.append(entry)
            added.append(entry)
            identities.add(identity)
    return {**settings, "packages": packages}, added


def sync(target, defaults):
    settings = json.loads(target.read_text(encoding="utf-8-sig")) if target.exists() else {}
    updated, added = merge_packages(settings, defaults)
    if updated == settings:
        return updated, added
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists():
        stamp = datetime.now().strftime("%Y%m%d-%H%M%S-%f")
        shutil.copy2(target, target.with_name(target.name + ".seep-backup-" + stamp))
    fd, temporary = tempfile.mkstemp(prefix=target.name + ".", dir=target.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as stream:
            json.dump(updated, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
        os.replace(temporary, target)
    finally:
        Path(temporary).unlink(missing_ok=True)
    return updated, added


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", type=Path, required=True)
    parser.add_argument("--defaults", type=Path, default=Path(__file__).with_name("pi-packages.json"))
    args = parser.parse_args(argv)
    try:
        settings, added = sync(args.target, json.loads(args.defaults.read_text(encoding="utf-8")))
    except (OSError, ValueError) as exc:
        parser.exit(1, f"[FAIL] Pi package configuration preserved: {exc}\n")
    print(json.dumps({"packages": len(settings["packages"]), "added": added}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
