#!/usr/bin/env python3
"""Text-only numeric case candidates; not an AST parser or opcode recovery."""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

MAX_INPUT = 8 * 1024 * 1024
PATTERN = re.compile(r"\bcase\s+(0[xX][0-9a-fA-F]+|[0-9]+)\s*:")


def candidates(data):
    if len(data) > MAX_INPUT:
        raise ValueError("input exceeds 8 MiB")
    text = data.decode("utf-8", errors="strict")
    rows = []
    last = 0
    byte_offset = 0
    line = 1
    for match in PATTERN.finditer(text):
        prefix = text[last:match.start()]
        byte_offset += len(prefix.encode("utf-8"))
        line += prefix.count("\n")
        raw = match.group(1)
        rows.append({"label": int(raw, 16 if raw.lower().startswith("0x") else 10),
                     "char_offset": match.start(), "byte_offset_utf8": byte_offset,
                     "line": line})
        last = match.start()
    return {"sha256": hashlib.sha256(data).hexdigest(), "candidates": rows,
            "limitations": "Includes comments/strings/nested switches; misses expressions; not confirmed opcodes"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        with args.file.open("rb") as stream:
            data = stream.read(MAX_INPUT + 1)
        print(json.dumps(candidates(data), ensure_ascii=False, indent=2))
        return 0
    except (OSError, ValueError) as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
