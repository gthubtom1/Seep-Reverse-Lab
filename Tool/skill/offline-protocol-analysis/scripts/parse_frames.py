#!/usr/bin/env python3
"""Bounded offline parser for a synthetic >IHI frame, not a network client."""
import argparse
import json
import struct
import sys
from pathlib import Path

MAGIC = 0x53454550
MAX_INPUT = 16 * 1024 * 1024


def parse_frames(data):
    if len(data) > MAX_INPUT:
        raise ValueError("input exceeds 16 MiB")
    rows = []
    offset = 0
    while offset < len(data):
        if len(data) - offset < 10:
            raise ValueError(f"truncated header at {offset}")
        magic, length, msg_type = struct.unpack_from(">IHI", data, offset)
        if magic != MAGIC:
            raise ValueError(f"bad magic at {offset}")
        end = offset + 10 + length
        if end > len(data):
            raise ValueError(f"truncated body at {offset}: declared {length}")
        rows.append({"start": offset, "end": end, "type": msg_type,
                     "body_hex": data[offset + 10:end].hex()})
        offset = end
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--hex")
    group.add_argument("--file", type=Path)
    args = parser.parse_args()
    try:
        if args.file:
            with args.file.open("rb") as stream:
                data = stream.read(MAX_INPUT + 1)
        else:
            if len(args.hex) > MAX_INPUT * 3:
                raise ValueError("hex input too large")
            data = bytes.fromhex(args.hex)
        print(json.dumps({"frames": parse_frames(data)}, indent=2))
        return 0
    except (OSError, ValueError) as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
