import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


CHECK = Path(__file__).resolve().parents[1] / "skills/iphone-duo/scripts/check_layout.py"


class DuoFrameChecks(unittest.TestCase):
    def run_checks(self, *frames):
        with tempfile.TemporaryDirectory() as tmp:
            paths = []
            for i, frame in enumerate(frames):
                path = Path(tmp) / f"{i}.json"
                path.write_text(json.dumps(frame), encoding="utf-8")
                paths.append(path)
            return subprocess.run([sys.executable, str(CHECK), *paths],
                                  text=True, capture_output=True, timeout=10)

    def test_center_uses_own_pane_and_mirrors_in_split_view(self):
        def pane(origin, input_x):
            return {"usable": [origin, 0, 320, 400],
                    "controls": {"input": [input_x, 340, 200, 60]},
                    "centered": ["input"]}

        self.assertEqual(self.run_checks(pane(0, 60), pane(80, 140)).returncode, 0)
        self.assertEqual(self.run_checks(pane(0, 100)).returncode, 1)

    def test_exact_contact_is_safe_but_overlap_cannot_use_alignment_tolerance(self):
        def pose(x, y):
            return {"usable": [0, 0, 600, 600],
                    "avoid": {"fold": [270, 0, 60, 600], "keyboard": [0, 400, 600, 200]},
                    "controls": {"send": [x, y, 50, 50]}, "tolerance": 2}

        self.assertEqual(self.run_checks(pose(220, 350)).returncode, 0)
        for frame in [pose(221, 350), pose(220, 351), pose(-1, 300)]:
            with self.subTest(frame=frame):
                self.assertEqual(self.run_checks(frame).returncode, 1)

    def test_bottom_alignment_is_opt_in_and_checked_for_every_file(self):
        frame = {"usable": [10, 0, 380, 700],
                 "controls": {"composer": [20, 600, 360, 60]}, "tolerance": 2}
        aligned = dict(frame, bottom={"composer": 662})
        gap = dict(frame, bottom={"composer": 690})
        self.assertEqual(self.run_checks(frame, aligned).returncode, 0)
        self.assertEqual(self.run_checks(gap, aligned).returncode, 1)

    def test_missing_names_and_malformed_geometry_never_pass(self):
        frame = {"usable": [0, 0, 50, 50], "controls": {"box": [0, 0, 25, 25]}}
        for change in [{"centered": ["missing"]}, {"tolerance": float("nan")},
                       {"usable": [0, 0, 0, 50]}, {"controls": {}}, {"avoids": {}}]:
            with self.subTest(change=change):
                self.assertEqual(self.run_checks(dict(frame, **change)).returncode, 2)
