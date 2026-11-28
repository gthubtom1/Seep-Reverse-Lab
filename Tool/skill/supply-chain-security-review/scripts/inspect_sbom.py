#!/usr/bin/env python3
"""Offline helper. Uses local inputs only; does not install or access the network."""
import argparse
import json
import sys
from pathlib import Path

def inspect(data):
    if not isinstance(data, dict):
        raise ValueError("expected SBOM object")
    if data.get("bomFormat") == "CycloneDX":
        kind, rows = "CycloneDX", data.get("components", [])
        version_key, id_key = "version", "bom-ref"
        document_version = data.get("specVersion")
    elif str(data.get("spdxVersion", "")).startswith("SPDX-"):
        kind, rows = "SPDX", data.get("packages", [])
        version_key, id_key = "versionInfo", "SPDXID"
        document_version = data["spdxVersion"]
    else:
        raise ValueError("expected CycloneDX or SPDX JSON")
    if not document_version or not isinstance(rows, list):
        raise ValueError("document version or component array invalid")
    findings, ids, count = [], set(), 0
    def visit(items, prefix="components", depth=0):
        nonlocal count
        if depth > 40:
            raise ValueError("component nesting exceeds 40")
        for i, row in enumerate(items):
            pos = f"{prefix}[{i}]"
            count += 1
            if not isinstance(row, dict):
                findings.append({"at":pos,"issue":"not_object"}); continue
            for key in ("name", version_key, id_key):
                if not isinstance(row.get(key), str) or not row[key].strip():
                    findings.append({"at":pos,"issue":"missing_"+key})
            rid = row.get(id_key)
            if isinstance(rid, str) and rid:
                if rid in ids:
                    findings.append({"at":pos,"issue":"duplicate_identifier","id":rid})
                ids.add(rid)
            if kind == "CycloneDX" and "components" in row:
                if not isinstance(row["components"], list):
                    raise ValueError(f"{pos}.components must be array")
                visit(row["components"],pos+".components",depth+1)
    visit(rows)
    if not count:
        findings.append({"at":"document","issue":"no_components"})
    return {"format":kind,"document_version":document_version,"components":count,"findings":findings,
            "limit":"structural triage only, not complete schema/license/CVE validation"}
def main():
    p=argparse.ArgumentParser(description="Offline CycloneDX/SPDX structural triage")
    p.add_argument("input",type=Path);args=p.parse_args()
    try:
        result=inspect(json.loads(args.input.read_text(encoding="utf-8-sig")))
        print(json.dumps(result,ensure_ascii=True,indent=2));return 1 if result["findings"] else 0
    except (OSError,UnicodeError,ValueError,RecursionError) as exc:
        print(json.dumps({"error":str(exc)}));return 2
if __name__ == "__main__":
    sys.exit(main())
