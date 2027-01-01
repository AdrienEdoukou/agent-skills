"""Every skill has the same shape, so the collection stays usable as it grows."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = sorted(p.parent for p in (ROOT / "skills").glob("*/SKILL.md"))
# What only exists on one person's computer, or should never be published.
PRIVATE = re.compile(r"/Users/|/home/\w|@gmail|\bsk-[A-Za-z0-9]{8}|gh[pousr]_[A-Za-z0-9]{20}|BEGIN [A-Z ]*PRIVATE KEY")


def head(text):
    block = re.match(r"---\n(.*?)\n---\n", text, re.S)
    return dict(re.findall(r"(?m)^([a-z-]+):\s*(.+)$", block[1])) if block else {}


class Shape(unittest.TestCase):
    def each(self):
        for folder in SKILLS:
            yield folder, (folder / "SKILL.md").read_text(encoding="utf-8")

    def test_header(self):
        for folder, text in self.each():
            with self.subTest(folder.name):
                fields = head(text)
                self.assertEqual(fields.get("name"), folder.name)
                self.assertRegex(folder.name, r"^[a-z0-9-]{3,64}$")
                self.assertLessEqual(len(fields["description"]), 1024)
                self.assertIn("Use ", fields["description"], "say when to use it")
                self.assertNotRegex(fields["description"], r"[<>]")

    def test_length_and_language(self):
        for folder, text in self.each():
            with self.subTest(folder.name):
                self.assertLess(len(text.splitlines()), 200)
                self.assertNotIn("\u2014", text)
                self.assertRegex(text, r"(?m)^# \S")

    def test_linked_files_exist(self):
        for folder, text in self.each():
            with self.subTest(folder.name):
                for target in re.findall(r"\]\(((?!https?:|#)[^)]+)\)", text):
                    self.assertTrue((folder / target).exists(), target)

    def test_each_has_a_page_an_example_a_picture_and_a_test(self):
        for folder, _ in self.each():
            with self.subTest(folder.name):
                name = folder.name
                for path in (f"docs/{name}.md", f"examples/{name}.md", f"images/{name}.webp", f"evals/{name}/prompt.md"):
                    self.assertTrue((ROOT / path).is_file(), path)
                self.assertTrue(list((ROOT / "evals" / name / "graders").glob("*.md")))
                self.assertIn(f"docs/{name}.md", (ROOT / "README.md").read_text(encoding="utf-8"))

    def test_nothing_private(self):
        for path in ROOT.rglob("*"):
            if path.suffix in {".md", ".py", ".json", ".yaml", ".yml", ".sh", ".txt", ".html", ".svg", ".csv"} \
                    and ".git" not in path.parts and "results" not in path.parts and path.name != "test_skills.py":
                found = PRIVATE.search(path.read_text(encoding="utf-8"))
                self.assertIsNone(found, f"{path.relative_to(ROOT)}: {found and found[0]}")

    def test_pages_have_no_dead_link(self):
        for page in [ROOT / "README.md", *(ROOT / "docs").glob("*.md"), *(ROOT / "examples").glob("*.md")]:
            text = page.read_text(encoding="utf-8")
            for target in re.findall(r"\]\(((?!https?:|#|mailto:)[^)\s]+)\)", text) + re.findall(r'src="((?!https?:)[^"]+)"', text):
                self.assertTrue((page.parent / target.split("#")[0]).exists(), f"{page.name}: {target}")

    def test_manifests_agree(self):
        plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
        market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
        self.assertEqual(market["plugins"][0]["name"], plugin["name"])
        self.assertEqual(len(SKILLS), 20)
        self.assertIn("Twenty", plugin["description"])


if __name__ == "__main__":
    unittest.main()
