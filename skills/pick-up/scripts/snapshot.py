#!/usr/bin/env python3
"""Summarize one local checkout without fetching, writing, or printing file contents."""
import argparse
import json
from pathlib import Path
import subprocess


def snapshot(checkout):
    # Disable rename detection so each NUL-delimited record describes one path.
    result = subprocess.run(
        ["git", "--no-optional-locks", "-c", "core.fsmonitor=false", "status",
         "--porcelain=v2", "--branch", "--no-renames", "-z", "--untracked-files=normal"],
        cwd=checkout, capture_output=True, check=True,
    )
    state = {"branch": None, "head": None, "upstream": None, "staged": [],
             "unstaged": [], "untracked": [], "conflicts": []}
    for record in result.stdout.decode("utf-8", "surrogateescape").split("\0"):
        if record.startswith("# branch.head "):
            branch = record.split(" ", 2)[2]
            state["branch"] = None if branch == "(detached)" else branch
        elif record.startswith("# branch.oid "):
            oid = record.split(" ", 2)[2]
            state["head"] = None if oid == "(initial)" else oid
        elif record.startswith("# branch.upstream "):
            state["upstream"] = record.split(" ", 2)[2]
        elif record.startswith("# branch.ab "):
            _, _, ahead, behind = record.split()
            state.update(ahead=int(ahead), behind=-int(behind))
        elif record.startswith("1 "):
            fields = record.split(" ", 8)
            xy, path = fields[1], fields[8]
            if xy[0] != ".":
                state["staged"].append(path)
            if xy[1] != ".":
                state["unstaged"].append(path)
        elif record.startswith("u "):
            state["conflicts"].append(record.split(" ", 10)[10])
        elif record.startswith("? "):
            state["untracked"].append(record[2:])
    return state


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", nargs="?", type=Path, default=Path.cwd())
    try:
        print(json.dumps(snapshot(parser.parse_args().checkout), indent=2))
    except (OSError, subprocess.CalledProcessError):
        parser.exit(1, "Cannot read Git status. Check the checkout and Git installation.\n")
