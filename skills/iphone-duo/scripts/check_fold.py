#!/usr/bin/env python3
"""Compare snapshots of an uninterrupted editing task across a fold and back."""
import argparse
import json
from pathlib import Path
import sys


FIELDS = {"surface", "item", "draft", "caret", "anchor", "sends"}


def check(trace):
    if not isinstance(trace, list) or len(trace) < 3:
        raise ValueError("supply at least three observations")
    for i, state in enumerate(trace):
        if not isinstance(state, dict) or set(state) != FIELDS:
            raise ValueError(f"step {i}: expected {', '.join(sorted(FIELDS))}")
        if state["surface"] not in ("cover", "inner"):
            raise ValueError(f"step {i}: surface must be cover or inner")
        for key in ("item", "anchor", "draft"):
            if not isinstance(state[key], str):
                raise ValueError(f"step {i}: expected a string for {key}")
        for key in ("caret", "sends"):
            if type(state[key]) is not int or state[key] < 0:
                raise ValueError(f"step {i}: expected a nonnegative integer for {key}")
    start = trace[0]
    if not all(start[k] for k in ("item", "anchor", "draft")):
        raise ValueError("start with a selected item, a visible row and a nonempty draft")
    if trace[-1]["surface"] != start["surface"] or all(
        row["surface"] == start["surface"] for row in trace
    ):
        raise ValueError("visit both surfaces and return to the starting surface")
    return [f"step {i} ({state['surface']}): {field} changed"
            for i, state in enumerate(trace[1:], 1)
            for field in sorted(FIELDS - {"surface"}) if state[field] != start[field]]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trace", type=Path, help="JSON array, see examples/fold.json")
    args = parser.parse_args()
    try:
        failures = check(json.loads(args.trace.read_text(encoding="utf-8")))
    except (OSError, ValueError) as error:
        parser.exit(2, f"Invalid fold trace: {error}\n")
    if failures:
        print("\n".join(failures))
        return 1
    print("Editing state and send count held across the supplied round trip.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
