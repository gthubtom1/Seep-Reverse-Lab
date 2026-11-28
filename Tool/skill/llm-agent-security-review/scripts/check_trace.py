#!/usr/bin/env python3
"""Offline helper. Uses local inputs only; does not install or access the network."""
import argparse
import json
import sys
from pathlib import Path

def main():
    p=argparse.ArgumentParser(description="Check mock application tool traces; does not call an LLM")
    p.add_argument("input",type=Path);a=p.parse_args()
    try:
        d=json.loads(a.input.read_text(encoding="utf-8-sig"))
        if not isinstance(d,dict) or not isinstance(d.get("calls"),list) or not isinstance(d.get("allowed_tools"),list):
            raise ValueError("calls and allowed_tools arrays required")
        if type(d.get("budget")) is not int or d["budget"]<0 or not isinstance(d.get("tenant"),str) or not d["tenant"]:
            raise ValueError("nonnegative integer budget and tenant required")
        if not all(isinstance(t,str) and t for t in d["allowed_tools"]):
            raise ValueError("allowed_tools must contain nonempty tool names")
        failures=[]
        if len(d["calls"])>d["budget"]: failures.append("call_budget")
        for i,c in enumerate(d["calls"]):
            if not isinstance(c,dict) or not isinstance(c.get("tool"),str) or not isinstance(c.get("tenant"),str):
                raise ValueError(f"call {i}: tool and tenant required")
            if c["tool"] not in d["allowed_tools"]:failures.append(f"{i}:tool")
            if c["tenant"]!=d["tenant"]:failures.append(f"{i}:tenant")
            if type(c.get("side_effect")) is not bool:
                raise ValueError(f"call {i}: side_effect boolean required")
            if c["side_effect"]:
                approved=c.get("approval_digest")
                if not isinstance(approved,str) or not approved.startswith("sha256:") or len(approved)!=71 or any(x not in '0123456789abcdef' for x in approved[7:]):
                    failures.append(f"{i}:approval_missing_or_invalid")
                elif approved!=c.get("actual_digest"):
                    failures.append(f"{i}:approval_changed")
        print(json.dumps({"calls":len(d["calls"]),"failures":failures,"limit":"metadata assertions only; verify export against execution layer"}))
        return 1 if failures else 0
    except (OSError,UnicodeError,ValueError) as exc:
        print(json.dumps({"error":str(exc)}));return 2
if __name__=="__main__":
    sys.exit(main())
