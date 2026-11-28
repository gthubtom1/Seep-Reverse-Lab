#!/usr/bin/env python3
"""Export function HLIL from a raw artifact using an already available BN SDK."""
import argparse
import hashlib
import json
import sys
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sample", type=Path)
    parser.add_argument("output", type=Path, help="new JSONL file; never overwrites")
    args = parser.parse_args()
    try:
        import binaryninja as bn
    except ImportError:
        print("DEGRADED: binaryninja SDK not importable; no analysis performed", file=sys.stderr)
        return 2
    try:
        digest = hashlib.sha256()
        with args.sample.open("rb") as stream:
            for block in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(block)
        view = bn.load(str(args.sample.resolve()))
        if view is None:
            raise ValueError("binaryninja.load returned no view")
        failed = 0
        with view as bv:
            bv.update_analysis_and_wait()
            with args.output.open("x", encoding="utf-8") as out:
                out.write(json.dumps({"kind": "metadata", "sample_sha256": digest.hexdigest(),
                                      "view_type": bv.view_type, "base": bv.start,
                                      "tool_version": bn.core_version()}) + "\n")
                for func in bv.functions:
                    row = {"kind": "function", "start": func.start, "name": func.name}
                    try:
                        hlil = func.hlil
                        if hlil is None:
                            raise ValueError("HLIL unavailable")
                        row.update(status="ok", hlil=str(hlil))
                    except Exception as exc:
                        failed += 1
                        row.update(status="error", error=str(exc))
                    out.write(json.dumps(row, ensure_ascii=False) + "\n")
        return 1 if failed else 0
    except Exception as exc:
        print(f"DEGRADED: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
