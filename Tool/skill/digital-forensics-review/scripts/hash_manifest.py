#!/usr/bin/env python3
"""Offline helper. Uses local inputs only; does not install or access the network."""
import argparse
import json
import sys
from pathlib import Path

import hashlib

def main():
    p=argparse.ArgumentParser(description="Hash explicit local regular files; never execute evidence")
    p.add_argument("files",nargs="+",type=Path);a=p.parse_args()
    rows=[];failed=False
    for path in a.files:
        try:
            if path.is_symlink() or not path.is_file(): raise ValueError("not a regular non-symlink file")
            before=path.stat();h=hashlib.sha256()
            with path.open("rb") as stream:
                for chunk in iter(lambda:stream.read(1024*1024),b""):h.update(chunk)
            after=path.stat()
            if (before.st_size,before.st_mtime_ns,before.st_ino)!=(after.st_size,after.st_mtime_ns,after.st_ino):
                raise ValueError("file changed while hashing")
            rows.append({"path":str(path.resolve()),"size":after.st_size,"sha256":h.hexdigest()})
        except (OSError,ValueError) as exc:
            failed=True;rows.append({"path":str(path),"error":str(exc)})
    print(json.dumps({"files":rows},ensure_ascii=True,indent=2));return 1 if failed else 0
if __name__=="__main__":
    sys.exit(main())
