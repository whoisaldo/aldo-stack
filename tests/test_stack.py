import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
CATALOG = json.loads((ROOT / "bank/catalog.json").read_text())


def invoke(*args, expected=0):
    process = subprocess.run([sys.executable, *args], text=True, capture_output=True, timeout=15)
    if process.returncode != expected:
        raise AssertionError(f"{args}: {process.returncode}\n{process.stdout}\n{process.stderr}")
    return process.stdout


class ProjectInstallTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.project = Path(tmp.name)
        self.skills = self.project / ".agents/skills"

    def run_tool(self, *args, expected=0):
        return invoke(ROOT / "aldo", *args, expected=expected)

    def project_tool(self, action, name, *args, agent="codex", expected=0):
        return self.run_tool(action, name, "--project", self.project, "--agent", agent,
                             *args, expected=expected)

    def test_find_skills_and_reject_service_dependent_install(self):
        self.assertIn("iphone-duo", self.run_tool("list", "KEYBOARD"))
        for name in ["remote", "fleet-secrets", "codex-image", "canvas-planning", "../"]:
            self.project_tool("install", name, "--apply", expected=2)
        self.assertEqual(list(self.project.iterdir()), [])

    def test_dry_run_install_verify_and_repeat_for_each_agent(self):
        for agent, parent in [("codex", ".agents"), ("claude", ".claude")]:
            dest = self.project / parent / "skills"
            self.assertIn("Preview", self.project_tool("install", "core", agent=agent))
            self.project_tool("doctor", "core", agent=agent, expected=1)
            self.assertFalse(dest.exists())
            self.project_tool("install", "core", "--apply", agent=agent)
            self.assertEqual(sorted(p.name for p in dest.iterdir()),
                             sorted(CATALOG["presets"]["core"]["skills"]))
            self.project_tool("doctor", "core", agent=agent)
            self.assertNotIn("installed", self.project_tool("install", "core", "--apply", agent=agent))
            self.assertTrue((dest / "pick-up/scripts/snapshot.py").is_file())

    def test_preserve_edits_and_preflight_the_whole_pack(self):
        self.project_tool("install", "ui-references", "--apply")
        existing = self.skills / "ui-references/SKILL.md"
        old = existing.read_bytes()
        existing.write_text("local version")
        self.project_tool("install", "duo", "--apply", expected=1)
        self.assertFalse((self.skills / "iphone-duo").exists())
        self.assertEqual(existing.read_text(), "local version")
        self.project_tool("doctor", "ui-references", expected=1)
        existing.write_bytes(old)
        extra = existing.with_name("custom.md")
        extra.write_text("keep")
        self.project_tool("doctor", "ui-references", expected=1)
        self.assertEqual(extra.read_text(), "keep")
        extra.unlink()
        self.project_tool("install", "duo", "--apply")
        (self.skills / "iphone-duo/scripts/check_layout.py").unlink()
        self.project_tool("doctor", "duo", expected=1)

    def test_avoid_symlink_destinations_and_children(self):
        elsewhere = self.project / "other"
        elsewhere.mkdir()
        for path in (self.skills.parent, self.skills, self.skills / "iphone-duo"):
            path.parent.mkdir(exist_ok=True)
            path.symlink_to(elsewhere, target_is_directory=True)
            self.project_tool("install", "duo", "--apply", expected=1 if path.parent == self.skills else 2)
            self.assertEqual(list(elsewhere.iterdir()), [])
            path.unlink()
        self.project_tool("install", "duo", "--apply")
        (self.skills / "iphone-duo/extra").symlink_to(elsewhere)
        self.project_tool("doctor", "duo", expected=1)

    def test_every_kit_is_reproducible_selective_and_does_not_overwrite(self):
        for name, entry in CATALOG["presets"].items():
            if not entry.get("pack"):
                continue
            a, b = [self.project / f"{name}-{key}.zip" for key in "ab"]
            result = self.run_tool("pack", name, "--output", a)
            self.assertIn(hashlib.sha256(a.read_bytes()).hexdigest(), result)
            self.run_tool("pack", name, "--output", b)
            self.run_tool("pack", name, "--output", a, expected=2)
            self.assertEqual(a.read_bytes(), b.read_bytes())
            with zipfile.ZipFile(a) as archive:
                self.assertIsNone(archive.testzip())
                paths = set(archive.namelist())
                self.assertEqual({p.split("/")[0] for p in paths}, {"LICENSE", "README.md", "skills"})
                self.assertEqual({p.split("/")[1] for p in paths if p.startswith("skills/")},
                                 set(entry["skills"]))
                self.assertEqual(archive.read("LICENSE"), (ROOT / "LICENSE").read_bytes())
                if name == "duo":
                    archive.extractall(self.project)
                    duo = self.project / "skills/iphone-duo"
                    invoke(duo / "scripts/check_fold.py", duo / "examples/fold.json")
                if name == "web":
                    self.assertIn("skills/frontend-design/LICENSE.txt", paths)

    def test_catalog_and_documentation_cover_the_distributed_skills(self):
        guide = (ROOT / "docs/skills.md").read_text()
        self.assertEqual(set(CATALOG["skills"]), set(CATALOG["presets"]["everything"]["skills"]))
        for name, entry in CATALOG["skills"].items():
            with self.subTest(skill=name):
                self.assertTrue((ROOT / entry["path"] / "SKILL.md").is_file())
                self.assertIn(f"(../{entry['path']}/SKILL.md)", guide)
                self.assertIn(entry["description"], guide)


class SnapshotTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name)
        self.git("init", "-b", "main")
        self.file = self.repo / "a b"

    def git(self, *args, expected=0):
        result = subprocess.run(["git", "-c", "user.email=test@example.org", "-c",
                                 "user.name=Fixture", "-c", "commit.gpgsign=false",
                                 "-c", "core.hooksPath=/dev/null", *args],
                                cwd=self.repo, capture_output=True, text=True, timeout=10)
        self.assertEqual(result.returncode, expected, result.stderr)
        return result.stdout.strip()

    def write_commit(self, contents):
        self.file.write_text(contents)
        self.git("add", ".")
        self.git("commit", "-m", "change")

    def snapshot(self):
        return json.loads(invoke(ROOT / "skills/pick-up/scripts/snapshot.py", self.repo))

    def test_initial_dirty_and_detached(self):
        self.assertIsNone(self.snapshot()["head"])
        self.write_commit("first")
        self.git("branch", "base")
        self.git("branch", "--set-upstream-to=base")
        self.write_commit("second")
        self.file.write_text("staged")
        self.git("add", self.file.name)
        self.file.write_text("working")
        (self.repo / "c\nd").touch()
        before = self.git("status", "--porcelain")
        state = self.snapshot()
        self.assertEqual((state["branch"], state["ahead"], state["behind"]), ("main", 1, 0))
        self.assertEqual(state["staged"], ["a b"])
        self.assertEqual(state["unstaged"], ["a b"])
        self.assertEqual(state["untracked"], ["c\nd"])
        self.assertEqual(self.git("status", "--porcelain"), before)
        self.git("switch", "--detach")
        self.assertIsNone(self.snapshot()["branch"])

    def test_conflicts_have_their_own_list(self):
        self.write_commit("first\n")
        self.git("switch", "-c", "side")
        self.write_commit("second\n")
        self.git("switch", "main")
        self.write_commit("third\n")
        self.git("merge", "side", expected=1)
        self.assertEqual(self.snapshot()["conflicts"], ["a b"])


class FoldTests(unittest.TestCase):
    def setUp(self):
        self.duo = ROOT / "skills/iphone-duo"
        self.trace = json.loads((self.duo / "examples/fold.json").read_text())

    def check(self, expected):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "trace.json"
            path.write_text(json.dumps(self.trace))
            return invoke(self.duo / "scripts/check_fold.py", path, expected=expected)

    def test_restoring_the_final_screen_does_not_mask_an_intermediate_failure(self):
        self.check(0)
        self.trace[1].update(draft="discarded", item="other", anchor="row-1", caret=0, sends=1)
        output = self.check(1)
        for field in ["draft", "item", "anchor", "caret", "sends"]:
            self.assertIn(f"{field} changed", output)
        self.assertNotIn("discarded", output)

    def test_incomplete_round_trip_and_wrong_types_are_rejected(self):
        self.trace[1]["surface"] = "cover"
        self.check(2)
        self.trace[1].update(surface="inner", sends=True)
        self.check(2)
        self.trace[1]["sends"] = 0
        self.trace.pop()
        self.check(2)
