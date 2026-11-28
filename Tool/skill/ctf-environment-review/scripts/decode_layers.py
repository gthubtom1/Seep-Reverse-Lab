#!/usr/bin/env python3
"""Offline helper. Uses local inputs only; does not install or access the network."""
import argparse
import json
import sys
from pathlib import Path

import base64
import codecs
import hashlib
import urllib.parse
MAX_BYTES=1024*1024

def main():
    p=argparse.ArgumentParser(description="One explicit bounded local decode; never execute decoded bytes")
    p.add_argument("--operation",required=True,choices=["hex","base64","base32","url","rot13"])
    g=p.add_mutually_exclusive_group(required=True);g.add_argument("--text");g.add_argument("--input",type=Path)
    a=p.parse_args()
    try:
        if a.input and a.input.stat().st_size>MAX_BYTES:raise ValueError("input exceeds 1 MiB")
        raw=a.input.read_bytes() if a.input else a.text.encode("utf-8")
        if len(raw)>MAX_BYTES:raise ValueError("input exceeds 1 MiB")
        text=raw.decode("ascii").strip()
        if a.operation=="hex":output=bytes.fromhex(text)
        elif a.operation=="base64":output=base64.b64decode(text,validate=True)
        elif a.operation=="base32":output=base64.b32decode(text)
        elif a.operation=="url":output=urllib.parse.unquote_to_bytes(text)
        else:output=codecs.decode(text,"rot_13").encode("ascii")
        if len(output)>MAX_BYTES:raise ValueError("output exceeds 1 MiB")
        print(json.dumps({"operation":a.operation,"input_sha256":hashlib.sha256(raw).hexdigest(),
              "output_sha256":hashlib.sha256(output).hexdigest(),"output_length":len(output),"output_hex":output.hex()}))
        return 0
    except (OSError,ValueError,UnicodeError) as exc:
        print(json.dumps({"error":str(exc)}));return 2
if __name__=="__main__":
    sys.exit(main())
