#!/usr/bin/env python3
"""Inspect Pi JSONL tool evidence without printing prompts, results or credentials.

A successful call is execution evidence, not proof that the model understood a
skill or completed a task. Bash reads are candidates requiring manual review.
"""
import argparse
import json
from pathlib import Path
import re


def audit(path):
    calls, results, rows = {}, {}, []
    for number, line in enumerate(Path(path).read_text(encoding="utf-8-sig").splitlines(), 1):
        if not line.strip():
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError as exc:
            raise ValueError(f"Invalid JSONL at line {number}") from exc
        rows.append(row)
    # A rewind/fork leaves abandoned entries on disk. Audit only the final leaf's
    # ancestry, as Pi does when reconstructing the selected branch.
    entries = {row["id"]: row for row in rows if "id" in row and "parentId" in row}
    if entries:
        leaf = next(row["id"] for row in reversed(rows) if row.get("id") in entries)
        branch, seen = [], set()
        while leaf is not None:
            if leaf in seen or leaf not in entries:
                raise ValueError("Invalid session branch ancestry")
            seen.add(leaf)
            branch.append(entries[leaf])
            leaf = entries[leaf]["parentId"]
        rows = list(reversed(branch))
    for row in rows:
        message = row.get("message", {})
        if row.get("type") != "message":
            continue
        if message.get("role") == "assistant":
            content = message.get("content", [])
            for part in content if isinstance(content, list) else []:
                if part.get("type") == "toolCall":
                    calls[part["id"]] = part
        elif message.get("role") == "toolResult":
            results[message.get("toolCallId")] = message
    report = {"successful_skill_reads": [], "bash_skill_read_candidates": [],
              "successful_seep_calls": [], "successful_mcp_management_calls": [],
              "failed_calls": [], "pending_calls": []}
    for call_id, call in calls.items():
        name, args = call.get("name", ""), call.get("arguments", {})
        result = results.get(call_id)
        if result is None:
            report["pending_calls"].append(name)
            continue
        if result.get("isError"):
            report["failed_calls"].append(name)
            continue
        if name in ("read", "read_file", "functions.read"):
            target = str(args.get("path", args.get("file_path", "")))
            if re.search(r"(?:^|[/\\])SKILL\.md$", target, re.I):
                report["successful_skill_reads"].append(target)
        if name in ("bash", "functions.bash"):
            command = args.get("command", "")
            if re.search(r"\b(cat|head|sed|Get-Content|type)\b", command, re.I) and re.search(r"SKILL\.md", command, re.I):
                # Shell compound commands may exit zero despite a failed read.
                report["bash_skill_read_candidates"].append(call_id)
        if name.startswith(("seep_", "mcp_seep_", "mcp__seep__")):
            report["successful_seep_calls"].append(name)
        if name in ("mcp_status", "mcp_connect"):
            report["successful_mcp_management_calls"].append(name)
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("session", type=Path)
    parser.add_argument("--require-skill", action="store_true", help="Require a successful dedicated skill read; Bash candidates need manual review")
    parser.add_argument("--require-mcp", action="store_true", help="Require an actual successful Seep business tool call")
    args = parser.parse_args(argv)
    try:
        report = audit(args.session)
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{exc}\n")
    report["scope"] = "Recorded tool execution only; no claim of task completion or model comprehension"
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return int((args.require_skill and not report["successful_skill_reads"]) or
               (args.require_mcp and not report["successful_seep_calls"]))


if __name__ == "__main__":
    raise SystemExit(main())
