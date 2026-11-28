#!/usr/bin/env python3
"""Version-locked display adapter for the published Pi Web UI (no package identity changes).

No network/build needed. Unknown bundles are preserved. Old chunks remain available
for existing clients; references use a new hash so a restart does not reuse cached UI.
"""
import argparse
from datetime import datetime
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

VERSION = "0.19.0"
BUNDLE_SHA256 = "e8056d5064c659f6883bc47e97d71db08c21f2ed9fc9d5fc96e451dffd91418f"
RECEIPT = ".seep-plugin-display.json"
HELPER = Path(__file__).with_name("pi-web") / "plugin-display-name.cjs"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def atomic_write(path, data):
    fd, temporary = tempfile.mkstemp(prefix=".seep-ui-", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(data)
        os.replace(temporary, path)
    finally:
        Path(temporary).unlink(missing_ok=True)


def discover_host():
    if os.environ.get("SEEP_PI_WEB_ROOT"):
        return Path(os.environ["SEEP_PI_WEB_ROOT"])
    command = shutil.which("pi-web")
    if command:
        for candidate in [Path(command).resolve().parent.parent,
                          Path(command).parent / "node_modules/@agegr/pi-web"]:
            if (candidate / "package.json").is_file():
                info = json.loads((candidate / "package.json").read_text(encoding="utf8"))
                if info.get("name") == "@agegr/pi-web":
                    return candidate
    return None


def validate_receipt(root, receipt):
    if not isinstance(receipt, dict) or receipt.get("version") != VERSION or not isinstance(receipt.get("files"), list) or not receipt["files"]:
        raise ValueError("Invalid or unsupported UI receipt; host preserved")
    # Never follow a receipt outside the selected host.
    for item in receipt["files"]:
        if not isinstance(item, dict) or "before" not in item or not isinstance(item.get("path"), str) or not isinstance(item.get("after"), str):
            raise ValueError("Invalid UI receipt file entry; host preserved")
        path = root / item["path"]
        if not path.resolve().is_relative_to(root.resolve()):
            raise ValueError("Invalid UI receipt path")
        if not path.is_file() or digest(path.read_bytes()) != item["after"]:
            raise ValueError(f"UI file changed since deployment; preserved: {item['path']}")


def plan(root):
    metadata = json.loads((root / "package.json").read_text(encoding="utf8"))
    if not isinstance(metadata, dict) or metadata.get("name") != "@agegr/pi-web" or metadata.get("version") != VERSION:
        raise ValueError(f"Only verified @agegr/pi-web {VERSION} is supported; host preserved")
    existing = root / RECEIPT
    if existing.exists():
        receipt = json.loads(existing.read_text(encoding="utf8"))
        validate_receipt(root, receipt)
        if receipt.get("helper") != digest(HELPER.read_bytes()):
            raise ValueError("Display adapter changed; restore the previous adapter before reapplying")
        return None, receipt
    chunks = [p for p in (root / ".next/static/chunks/app").glob("page-*.js")
              if digest(p.read_bytes()) == BUNDLE_SHA256]
    if len(chunks) != 1:
        raise ValueError("Published UI bundle fingerprint does not match; host preserved")
    original = chunks[0]
    source = original.read_text(encoding="utf8")
    helper = HELPER.read_text(encoding="utf8").split("// Node test export;", 1)[0]
    replacements = [
        ('function fg(e){', helper + '\nfunction fg(e){'),
        ('className:`is-grow${e.disabled?" is-muted":""}`,children:e.source',
         'className:`is-grow${e.disabled?" is-muted":""}`,children:__seepPluginLabelV1(e,_)'),
        ('title:e.description??e.source', 'title:[e.source,e.description].filter(Boolean).join("\\n")'),
    ]
    for before, after in replacements:
        if source.count(before) != 1:
            raise ValueError("Verified UI rendering anchor missing or ambiguous; host preserved")
        source = source.replace(before, after, 1)
    patched = source.encode("utf8")
    name = "page-" + digest(patched)[:16] + ".js"
    new_chunk = original.with_name(name)
    if new_chunk.exists() and new_chunk.read_bytes() != patched:
        raise ValueError("New chunk filename is already occupied; preserved")
    references = []
    for path in sorted((root / ".next").rglob("*")):
        if not path.is_file():
            continue
        # The exact old filename is safe to replace in generated manifests,
        # HTML/RSC and route caches. Equal filename lengths retain RSC framing.
        data = path.read_bytes()
        if original.name.encode() in data:
            references.append((path, data, data.replace(original.name.encode(), name.encode())))
    if not references:
        raise ValueError("No UI bundle references found; host preserved")
    return {"chunk": new_chunk, "data": patched, "references": references}, None


def apply(root):
    changes, existing = plan(root)
    if existing:
        return {"state": "already-applied", "version": VERSION}
    # Parse the complete generated bundle before writing to the host.
    node = shutil.which("node")
    if not node:
        raise ValueError("Node is required to verify the generated UI bundle")
    with tempfile.TemporaryDirectory(prefix="seep-ui-check-") as scratch:
        check = Path(scratch) / "bundle.js"
        check.write_bytes(changes["data"])
        subprocess.run([node, "--check", str(check)], check=True, capture_output=True)
    backup = root / ".seep-ui-backups" / datetime.now().strftime("%Y%m%d-%H%M%S-%f")
    for path, before, _ in changes["references"]:
        if path.read_bytes() != before:
            raise ValueError("UI changed during preflight; no host changes made")
        saved = backup / path.relative_to(root)
        saved.parent.mkdir(parents=True, exist_ok=True)
        saved.write_bytes(before)
    receipt = {"version": VERSION, "helper": digest(HELPER.read_bytes()), "backup": str(backup.relative_to(root)),
               "files": [{"path": str(path.relative_to(root)), "before": digest(before), "after": digest(after)}
                         for path, before, after in changes["references"]]}
    chunk = changes["chunk"]
    receipt["files"].append({"path": str(chunk.relative_to(root)), "before": None, "after": digest(changes["data"])})
    try:
        atomic_write(chunk, changes["data"])
        for path, _, after in changes["references"]:
            atomic_write(path, after)
        atomic_write(root / RECEIPT, json.dumps(receipt, indent=2).encode("utf8"))
    except OSError:
        for path, before, _ in changes["references"]:
            atomic_write(path, before)
        # Keep the new chunk harmlessly available for any clients that saw it.
        raise
    return {"state": "applied", "version": VERSION, "backup": str(backup), "restartRequired": True}


def restore(root):
    receipt = json.loads((root / RECEIPT).read_text(encoding="utf8"))
    validate_receipt(root, receipt)
    metadata = json.loads((root / "package.json").read_text(encoding="utf8"))
    if metadata.get("name") != "@agegr/pi-web" or metadata.get("version") != receipt.get("version"):
        raise ValueError("Host version changed; old UI backup will not be restored over it")
    if not isinstance(receipt.get("backup"), str):
        raise ValueError("Invalid UI backup path")
    backup = root / receipt["backup"]
    if not backup.resolve().is_relative_to(root.resolve()):
        raise ValueError("Invalid UI backup path")
    originals = []
    for item in receipt["files"]:
        if item["before"] is None:
            continue
        data = (backup / item["path"]).read_bytes()
        if digest(data) != item["before"]:
            raise ValueError("UI backup checksum mismatch; host preserved")
        originals.append((root / item["path"], data))
    for path, data in originals:
        atomic_write(path, data)
    (root / RECEIPT).unlink()
    return {"state": "restored", "restartRequired": True}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host-root", type=Path)
    parser.add_argument("--auto", action="store_true", help="Installer: skip absent or unsupported hosts without failing core Pi deployment")
    actions = parser.add_mutually_exclusive_group()
    actions.add_argument("--apply", action="store_true")
    actions.add_argument("--restore", action="store_true")
    args = parser.parse_args(argv)
    try:
        root = args.host_root or discover_host()
        if root is None:
            if args.auto:
                print(json.dumps({"state": "skipped", "reason": "Pi Web not installed"}))
                return 0
            raise ValueError("Pi Web not found; pass --host-root")
        root = root.resolve()
        if args.restore:
            result = restore(root)
        elif args.apply:
            result = apply(root)
        else:
            changes, existing = plan(root)
            result = {"state": "already-applied" if existing else "ready", "version": VERSION,
                      "referenceFiles": len(changes["references"]) if changes else len(existing["files"]), "dryRun": True}
        print(json.dumps(result, ensure_ascii=False))
        return 0
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        print(json.dumps({"state": "skipped" if args.auto else "failed", "reason": str(exc)}, ensure_ascii=False))
        return 0 if args.auto else 1


if __name__ == "__main__":
    raise SystemExit(main())
