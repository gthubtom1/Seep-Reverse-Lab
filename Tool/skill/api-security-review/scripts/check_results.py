#!/usr/bin/env python3
"""Offline helper. Uses local inputs only; does not install or access the network."""
import argparse
import json
import sys
from pathlib import Path

COVERAGE_NOTE = "Submitted records only; planned matrix completeness and missing allow/deny controls are not checked."

def main():
    p = argparse.ArgumentParser(description="Check exported synthetic API authorization results")
    p.add_argument("input", type=Path)
    args = p.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8-sig"))
        if not isinstance(data, list) or not data:
            raise ValueError("expected nonempty result array")
        failures, ids = [], set()
        for i, row in enumerate(data):
            if not isinstance(row, dict):
                raise ValueError(f"row {i}: expected object")
            name = row.get("id")
            if not isinstance(name, str) or not name or name in ids:
                raise ValueError(f"row {i}: missing/duplicate id")
            ids.add(name)
            if row.get("expected") not in ("allow", "deny") or row.get("actual") not in ("allow", "deny"):
                raise ValueError(f"{name}: invalid expected/actual")
            if not isinstance(row.get("state_ok"), bool) or not isinstance(row.get("evidence"), str) or not row["evidence"].strip():
                raise ValueError(f"{name}: state_ok boolean and evidence location required")
            if row["expected"] != row["actual"] or not row["state_ok"]:
                failures.append(name)
        print(json.dumps({"total": len(data), "passed": len(data)-len(failures), "failed": failures,
                          "coverage_checked": False, "coverage_note": COVERAGE_NOTE}))
        return 1 if failures else 0
    except (OSError, UnicodeError, ValueError) as exc:
        print(json.dumps({"error": str(exc), "coverage_checked": False, "coverage_note": COVERAGE_NOTE})); return 2
if __name__ == "__main__":
    sys.exit(main())
