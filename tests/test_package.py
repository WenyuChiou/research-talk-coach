"""Offline packaging regression tests. These do not score audience comprehension."""

import json
from pathlib import Path
import re
import shutil
import tempfile
import unittest
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "research-talk-coach"


def local_links(directory):
    for source in directory.rglob("*.md"):
        for target in re.findall(r"!?\[[^\]]*\]\(([^)]+)\)", source.read_text(encoding="utf-8")):
            target = target.strip().strip("<>")
            if target.startswith("#"):
                continue
            parsed = urlsplit(target)
            if parsed.scheme in {"https", "http", "mailto"}:
                continue
            if parsed.scheme or target.startswith(("/", "\\")):
                raise AssertionError(f"Nonportable local link in {source.name}: {target}")
            yield source, (source.parent / unquote(parsed.path)).resolve()


class PackageTests(unittest.TestCase):
    def test_skill_entrypoint_and_frontmatter(self):
        content = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(content.startswith("---\n"))
        frontmatter = content.split("---", 2)[1]
        self.assertRegex(frontmatter, r"(?m)^name: research-talk-coach$")
        self.assertRegex(frontmatter, r"(?m)^description: .+")

    def test_installed_directory_is_self_contained(self):
        with tempfile.TemporaryDirectory() as temporary:
            installed = Path(temporary) / "research-talk-coach"
            shutil.copytree(SKILL, installed)
            links = list(local_links(installed))
            self.assertTrue(links)
            for source, destination in links:
                self.assertTrue(destination.is_relative_to(installed), source)
                self.assertTrue(destination.is_file(), destination)

    def test_public_skill_contains_only_portable_resources(self):
        expected = {
            "SKILL.md", "agents/openai.yaml", "references/paper-to-talk.md",
            "references/slides-and-script.md", "references/rehearsal-and-qa.md",
        }
        actual = {p.relative_to(SKILL).as_posix() for p in SKILL.rglob("*") if p.is_file()}
        self.assertEqual(expected, actual)

    def test_skill_has_no_machine_paths_or_recording_links(self):
        for path in SKILL.rglob("*"):
            if path.is_file():
                text = path.read_text(encoding="utf-8")
                self.assertNotRegex(text, r"(?i)[a-z]:[/\\](?:Users|home)[/\\]")
                self.assertNotRegex(text, r"/(?:Users|home)/[^ /]+/")
                self.assertNotIn("drive.google.com/file/", text)

    def test_documentation_links_resolve_inside_repository(self):
        for source, destination in local_links(ROOT):
            self.assertTrue(destination.is_relative_to(ROOT), source)
            self.assertTrue(destination.exists(), destination)

    def test_behavioral_fixtures_are_distinct_and_complete(self):
        cases = json.loads((ROOT / "evals" / "cases.json").read_text(encoding="utf-8"))
        self.assertEqual(len(cases), len({case["id"] for case in cases}))
        self.assertGreaterEqual(len(cases), 4)
        for case in cases:
            self.assertTrue(case["request"])
            self.assertTrue(case["expected_behavior"])
            self.assertIn(case["mode"], {"produce", "plan", "edit", "review"})

    def test_social_preview_is_uploadable(self):
        cover = ROOT / "docs" / "assets" / "social-preview.jpg"
        self.assertLess(cover.stat().st_size, 1_000_000)
        self.assertEqual(cover.read_bytes()[:2], b"\xff\xd8")


if __name__ == "__main__":
    unittest.main()
