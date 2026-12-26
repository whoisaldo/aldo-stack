#!/usr/bin/env python3
"""Check measured Duo frames in one pane. See references/testing.md for input."""
import argparse
import json
import math
import sys
from pathlib import Path


def number(value):
    if type(value) not in (int, float) or not math.isfinite(value):
        raise ValueError(f"expected a finite number, got {value!r}")
    return value


def edges(frame):
    if not isinstance(frame, list) or len(frame) != 4:
        raise ValueError(f"expected [x, y, width, height], got {frame!r}")
    x, y, width, height = map(number, frame)
    if width <= 0 or height <= 0:
        raise ValueError(f"nonpositive frame size {frame!r}")
    return x, y, x + width, y + height


def mapping(value, name):
    if not isinstance(value, dict):
        raise ValueError(f"{name} must be an object")
    return value


def check(data):
    extra = set(mapping(data, "input")) - {
        "usable", "controls", "avoid", "centered", "bottom", "tolerance"
    }
    if extra:
        raise ValueError(f"unknown keys {sorted(extra)}")
    if "usable" not in data or not data.get("controls"):
        raise ValueError("supply usable and at least one control")
    left, top, right, bottom = edges(data["usable"])
    controls = mapping(data["controls"], "controls")
    avoid = {k: edges(v) for k, v in mapping(data.get("avoid", {}), "avoid").items()}
    lines = mapping(data.get("bottom", {}), "bottom")
    centered = data.get("centered", [])
    if not isinstance(centered, list) or not all(isinstance(k, str) for k in centered):
        raise ValueError("centered must be a list of control names")
    missing = (set(centered) | set(lines)) - set(controls)
    if missing:
        raise ValueError(f"missing frames for {sorted(missing)}")
    tolerance = number(data.get("tolerance", 0))
    if tolerance < 0:
        raise ValueError("tolerance must be nonnegative")

    failures = []
    for name, frame in controls.items():
        x, y, end_x, end_y = edges(frame)
        if x < left or end_x > right or y < top or end_y > bottom:
            failures.append(f"{name} extends outside usable bounds")
        for obstacle, (a, b, c, d) in avoid.items():
            if min(end_x, c) > max(x, a) and min(end_y, d) > max(y, b):
                failures.append(f"{name} overlaps {obstacle}")
        if name in centered:
            delta = (x + end_x - left - right) / 2
            if abs(delta) > tolerance:
                failures.append(f"{name} center offset {delta:+g} (+ right)")
        if name in lines:
            delta = end_y - number(lines[name])
            if abs(delta) > tolerance:
                failures.append(f"{name} bottom offset {delta:+g} (+ down)")
    return failures


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", type=Path, nargs="+", help="one JSON file per state and pane")
    status = 0
    for path in parser.parse_args().files:
        try:
            failures = check(json.loads(path.read_text(encoding="utf-8")))
        except (OSError, ValueError, OverflowError) as error:
            print(f"{path}: invalid input: {error}", file=sys.stderr)
            status = 2
            continue
        if failures:
            status = max(status, 1)
            for failure in failures:
                print(f"{path}: {failure}")
        else:
            print(f"{path}: supplied frame checks passed")
    return status


if __name__ == "__main__":
    sys.exit(main())
