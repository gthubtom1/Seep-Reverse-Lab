#!/usr/bin/env python3
"""Offline helper. Uses local inputs only; does not install or access the network."""
import argparse
import json
import sys
from pathlib import Path

from email import policy
from email.parser import BytesParser
from email.utils import getaddresses
import hashlib

def main():
    p=argparse.ArgumentParser(description="Parse local EML; no DNS, DKIM verification or attachment execution")
    p.add_argument("input",type=Path);a=p.parse_args()
    try:
        if a.input.stat().st_size>25*1024*1024:raise ValueError("EML exceeds 25 MiB limit")
        raw=a.input.read_bytes();mail=BytesParser(policy=policy.default).parsebytes(raw)
        result={"sha256":hashlib.sha256(raw).hexdigest(),"claimed_headers":{},"received_count":len(mail.get_all("Received",[])),
                "mime_types":[p.get_content_type() for p in mail.walk()],"parser_defects":[str(x) for part in mail.walk() for x in part.defects],
                "limit":"header claims only; trust boundary and cryptographic authentication NOT verified"}
        for name in ("From","Sender","Reply-To","Return-Path"):
            result["claimed_headers"][name]=getaddresses([str(v) for v in mail.get_all(name,[])])
        result["claimed_headers"]["Authentication-Results"]=[str(v) for v in mail.get_all("Authentication-Results",[])]
        result["claimed_headers"]["DKIM-Signature"]=[str(v) for v in mail.get_all("DKIM-Signature",[])]
        print(json.dumps(result,ensure_ascii=True,indent=2));return 0
    except (OSError,ValueError,RecursionError) as exc:
        print(json.dumps({"error":str(exc)}));return 2
if __name__=="__main__":
    sys.exit(main())
