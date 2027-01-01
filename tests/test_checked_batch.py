"""The batch checker against models that make the mistakes real ones make."""
import json
import subprocess
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "skills" / "checked-batch" / "scripts" / "checked_batch.py"
sys.path.insert(0, str(SCRIPT.parent))
from checked_batch import belongs, judge, needed, questions  # noqa: E402

ITEMS = [f"Line {n} says hello" if n % 3 else f"{n} birds fly | away" for n in range(1, 101)]
MODEL = """
import re, sys
from pathlib import Path
asked = re.findall(r"(?m)^(\\d+)\\|(.*)$", sys.stdin.read())
first = not Path({flag!r}).exists()
Path({flag!r}).write_text("x")
good = [(n, " ".join(re.findall(r"\\w+", t)), "done " + n) for n, t in asked]
{fault}
print("\\n".join("|".join(row) for row in good))
"""
FAULTS = {
    "skips a line and moves the rest up": "if first: good = [(n, a[1], a[2]) for (n, *_), a in zip(good, good[:46] + good[47:])]",
    "merges the same two lines whenever it can": "at = [n for n, *_ in good].index('10') if '10' in [n for n, *_ in good] else 999; good[at:at + 2] = [(good[at][0], good[at][1], 'two in one')] if len(good) > at + 1 else good[at:at + 2]",
    "merges two lines": "if first: good[9:11] = [(good[9][0], good[9][1], 'two in one')]",
    "answers a line twice": "if first: good.insert(5, (good[5][0], good[5][1], 'something else'))",
    "adds a line that does not exist": "good.append(('999', 'Line 999', 'invented'))",
    "forgets the copied words": "if first: good = [(n, '', r) for n, _, r in good]",
    "talks around the answer": "print('Sure! Here are your results:'); good.append(('', '', ''))",
    "stops halfway": "if first: good = good[:50]",
}


class Judge(unittest.TestCase):
    def test_the_copied_words_must_match(self):
        self.assertTrue(belongs("come on", "Come on, let's go!"))
        self.assertTrue(belongs("L'été", "L'été arrive"))
        self.assertTrue(belongs("ok", "ok"))
        self.assertTrue(belongs("...", "..."))
        self.assertTrue(belongs("- Yes,", "- Yes, I know.", ["No.", "- Yes, I know."]))
        self.assertTrue(belongs("\u201cHi\u201d he", '"Hi" he said'))
        self.assertFalse(belongs("Come", "Come on, let's go!", ["Come back.", "Come on, let's go!"]))
        self.assertFalse(belongs("", "Come on"))
        self.assertFalse(belongs("something", "..."))

    def test_items_that_start_alike_need_more_words(self):
        items = ["I like cats", "I like dogs", "I like dogs a lot", "I like cats"]
        self.assertEqual(needed(items), (4, set()))
        good, refused = judge("1|I like dogs|dog\n2|I like cats|cat\n3|I like dogs a|more", items, {})
        self.assertEqual((good, len(refused)), ({3: "more"}, 2))

    def test_a_batch_answers_only_for_itself(self):
        good, _ = judge("1|a b|one\n2|c d|wrong place", ["a b", "c d"], {}, [1])
        self.assertEqual(good, {1: "one"})

    def test_an_answer_may_contain_the_separator(self):
        good, _ = judge("1|a b|yes | no", ["a b c"], {})
        self.assertEqual(good, {1: "yes | no"})
        asked = questions(["Director | Jane Doe", "Director | John Doe"], [1, 2])
        self.assertIn("1|Director \u00a6 Jane Doe", asked)
        good, _ = judge("1|Director \u00a6 Jane|Jane \u00a6 film", ["Director | Jane Doe", "Director | John Doe"], {})
        self.assertEqual(good, {1: "Jane | film"})

    def test_items_told_apart_only_by_a_sign_or_their_end(self):
        """Found by Codex: these answers could be swapped without being noticed."""
        long = "one two three four five six seven eight nine ten eleven twelve "
        for first, second in (("pay -500", "pay +500"), ("No!", "No?"), ("-5.", "5."), (long + "north", long + "south")):
            items = [first, second, "something else"]
            self.assertIn("copy the whole item, because another one starts the same way: 1, 2.", questions(items, [1, 2, 3]))
            self.assertEqual(judge(f"1|{second}|a\n2|{first}|b\n3|something else|c", items, {})[0], {3: "c"})
            self.assertEqual(judge(f"1|{first}|a\n2|{second}|b\n3|something|c", items, {})[0], {1: "a", 2: "b", 3: "c"})


class Runs(unittest.TestCase):
    def setUp(self):
        box = tempfile.TemporaryDirectory()
        self.addCleanup(box.cleanup)
        self.box = Path(box.name)
        (self.box / "items.txt").write_text("\n".join(ITEMS) + "\n")
        (self.box / "task.txt").write_text("Say done and the number.")

    def go(self, *args):
        return subprocess.run([sys.executable, str(SCRIPT), *map(str, args)], capture_output=True, text=True, cwd=self.box)

    def model(self, fault):
        path = self.box / "model.py"
        path.write_text(textwrap.dedent(MODEL).format(flag=str(self.box / "called"), fault=fault))
        return ["--", sys.executable, str(path)]

    def rows(self):
        return [line.split("\t") for line in (self.box / "out.tsv").read_text().splitlines()[1:]]

    def test_every_fault_is_caught_and_repaired(self):
        for name, fault in FAULTS.items():
            with self.subTest(name):
                (self.box / "called").unlink(missing_ok=True)
                done = self.go("run", "items.txt", "out.tsv", "--task", "task.txt", "--size", 100, *self.model(fault))
                self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
                self.assertEqual([row[2] for row in self.rows()], [f"done {n}" for n in range(1, 101)])

    def test_what_never_comes_back_is_named(self):
        done = self.go("run", "items.txt", "out.tsv", "--task", "task.txt",
                       *self.model("good = [row for row in good if row[0] != '7']"))
        self.assertEqual(done.returncode, 1)
        self.assertIn("1 items have no answer: 7", done.stderr)
        self.assertFalse((self.box / "out.tsv").exists())

    def test_a_broken_command_is_reported(self):
        done = self.go("run", "items.txt", "out.tsv", "--task", "task.txt", "--rounds", 1, "--", "/no/such/program")
        self.assertEqual(done.returncode, 1)
        self.assertIn("The command failed", done.stderr)

    def test_by_hand(self):
        self.assertEqual(self.go("start", "items.txt", "work", "--size", 60).returncode, 0)
        self.assertEqual(self.go("check", "work").returncode, 1)
        for name in ("001", "002"):
            asked = [line.split("|", 1) for line in (self.box / f"work/ask-{name}.txt").read_text().splitlines()
                     if line[:1].isdigit() and "|" in line]
            rows = [f"{n}|{t.replace('|', ' ')}|ok {n}" for n, t in asked if n != "12"]
            (self.box / f"work/answer-{name}.txt").write_text("\n".join(rows))
        again = self.go("check", "work")
        self.assertIn("98 of 100 done", again.stdout)  # 12 is missing, and 11 may have swallowed it
        self.assertEqual(self.go("finish", "work", "out.tsv").returncode, 1)
        self.assertIn("11|Line 11 says hello", (self.box / "work/ask-003.txt").read_text())
        self.assertIn("12|12 birds fly \u00a6 away", (self.box / "work/ask-004.txt").read_text())  # alone: nothing to merge with
        (self.box / "work/answer-003.txt").write_text("11|Line 11|ok 11")
        (self.box / "work/answer-004.txt").write_text("12|12 birds|ok 12")
        self.assertEqual(self.go("check", "work").returncode, 0)
        self.assertEqual(self.go("finish", "work", "out.tsv").returncode, 0)
        self.assertEqual(self.rows()[11], ["12", "12 birds fly | away", "ok 12"])
        self.assertEqual(json.loads((self.box / "work/state.json").read_text())["open"], [])


if __name__ == "__main__":
    unittest.main()
