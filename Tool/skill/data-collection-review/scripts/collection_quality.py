#!/usr/bin/env python3
"""Offline helper. Uses local inputs only; does not install or access the network."""
import argparse
import json
import sys
from pathlib import Path

from collections import Counter
MAX_LINE=1024*1024

def shape(value,depth=0):
    if depth>40:raise ValueError("shape depth exceeds 40")
    if isinstance(value,dict):return {k:shape(v,depth+1) for k,v in sorted(value.items())}
    if isinstance(value,list):return {"array_of":sorted(set(json.dumps(shape(v,depth+1),sort_keys=True) for v in value))}
    if value is None:return "null"
    if isinstance(value,bool):return "boolean"
    if isinstance(value,(int,float)):return "number"
    return "string"

def main():
    p=argparse.ArgumentParser(description="Read JSONL and report bad rows, required fields, duplicate keys and all shapes")
    p.add_argument("input",type=Path);p.add_argument("--required",nargs="*",default=[])
    p.add_argument("--key",required=True);p.add_argument("--max-records",type=int,default=100000)
    a=p.parse_args()
    if a.max_records<1:p.error("max-records must be positive")
    errors=[];seen={};shapes=Counter();total=objects=0
    try:
        with a.input.open("rb") as stream:
            while True:
                raw=stream.readline(MAX_LINE+1)
                if not raw:break
                total+=1
                if len(raw)>MAX_LINE:raise ValueError(f"line {total}: exceeds 1 MiB; analysis incomplete")
                if total>a.max_records:raise ValueError("record budget exhausted; analysis incomplete")
                try:
                    row=json.loads(raw.decode("utf-8-sig"),parse_constant=lambda v: (_ for _ in ()).throw(ValueError("nonstandard number "+v)))
                    if not isinstance(row,dict):raise ValueError("record is not an object")
                    structure=json.dumps(shape(row),sort_keys=True,ensure_ascii=True)
                except (ValueError,UnicodeError,RecursionError) as exc:
                    errors.append({"line":total,"issue":"invalid_record","detail":str(exc)});continue
                objects+=1;shapes[structure]+=1
                for key in a.required:
                    if key not in row or row[key] is None or row[key]=="":errors.append({"line":total,"issue":"missing_field","field":key})
                key=row.get(a.key)
                if not isinstance(key,(str,int)) or isinstance(key,bool) or key=="":
                    errors.append({"line":total,"issue":"invalid_key"});continue
                token=json.dumps(key)
                if token in seen:errors.append({"line":total,"issue":"duplicate_key","first_line":seen[token]})
                else:seen[token]=total
        if not total:errors.append({"issue":"empty_input"})
        print(json.dumps({"lines":total,"object_records":objects,"issues":errors,
                          "shapes":[{"shape":json.loads(s),"count":n} for s,n in sorted(shapes.items())]},ensure_ascii=True,indent=2))
        return 1 if errors else 0
    except (OSError,ValueError) as exc:
        print(json.dumps({"error":str(exc),"lines_seen":total,"complete":False}));return 2
if __name__=="__main__":
    sys.exit(main())
