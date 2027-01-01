"""The estimate ledger of project-capacity. Run: python3 -m unittest discover tests"""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1] / "skills" / "project-capacity"
SCRIPT = SKILL / "scripts" / "calibration.py"


class Ledger(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        self.ledger = Path(self.folder.name) / "calibration.json"

    def run_it(self, *args, ok=True):
        done = subprocess.run([sys.executable, str(SCRIPT), *map(str, args)], capture_output=True, text=True,
                              env={**os.environ, "CAPACITY_LEDGER": str(self.ledger)})
        self.assertEqual(done.returncode == 0, ok, done.stderr)
        return json.loads(done.stdout) if ok else done.stderr

    def block(self, name, low, high, seconds):
        self.run_it("plan", "--id", name, "--project", "demo", "--estimated-min", low, "--estimated-max", high)
        self.run_it("start", "--id", name)
        return self.run_it("finish", "--id", name, "--actual-seconds", seconds)

    def test_a_new_ledger_changes_nothing(self):
        self.assertEqual(self.run_it("apply", 10, 20)["calibratedSeconds"], [600, 1200])

    def test_the_first_block_sets_the_coefficient(self):
        # planned 20 to 40 minutes, took 15: half of the midpoint
        self.assertEqual(self.block("a", 20, 40, 900)["coefficient"], 0.5)
        self.assertEqual(self.run_it("apply", 10, 20)["calibratedSeconds"], [300, 600])

    def test_later_blocks_move_it_gently(self):
        self.block("a", 20, 40, 900)
        self.assertEqual(self.block("b", 20, 40, 1800)["coefficient"], 0.675)  # 0.65 x 0.5 + 0.35 x 1

    def test_one_wild_block_is_limited(self):
        self.assertEqual(self.block("a", 1, 1, 60000)["coefficient"], 2.5)

    def test_a_planned_block_teaches_nothing(self):
        self.run_it("plan", "--id", "a", "--project", "demo", "--estimated-min", 5, "--estimated-max", 9)
        seen = self.run_it("show")
        self.assertEqual((seen["sampleCount"], seen["pendingCount"], seen["coefficient"]), (0, 1, 1.0))

    def test_finishing_twice_counts_once(self):
        self.block("a", 20, 40, 900)
        self.assertTrue(self.run_it("finish", "--id", "a", "--actual-seconds", 5)["alreadyCompleted"])
        self.assertEqual(self.run_it("show")["sampleCount"], 1)

    def test_costs_keep_the_first_estimate_and_the_new_one(self):
        self.run_it("plan", "--id", "a", "--project", "demo", "--label", "Block 1", "--estimated-min", 5,
                    "--estimated-max", 9, "--estimated-cost-min", 0.5, "--estimated-cost-max", 1.5,
                    "--cost-model", "any", "--cost-effort", "medium")
        self.run_it("start", "--id", "a")
        self.run_it("finish", "--id", "a", "--actual-seconds", 300, "--reestimated-cost", 0.9)
        costs = self.run_it("costs", "--project", "demo")
        self.assertEqual(costs["initialTotal"], {"minimum": 0.5, "maximum": 1.5})
        self.assertEqual(costs["updatedTotal"], {"minimum": 0.9, "maximum": 0.9})

    def test_the_skill_folder_is_never_written(self):
        before = (SKILL / "references" / "calibration.json").read_bytes()
        self.ledger = self.ledger.parent / "new" / "folder" / "ledger.json"
        self.block("a", 20, 40, 900)
        self.assertEqual((SKILL / "references" / "calibration.json").read_bytes(), before)
        self.assertEqual(self.run_it("show")["ledger"], str(self.ledger))

    def test_eight_at_once_all_count(self):
        commands = [subprocess.Popen([sys.executable, str(SCRIPT), "plan", "--id", f"b{n}", "--project", "demo", "--estimated-min", "1",
                                      "--estimated-max", "2"], stdout=subprocess.DEVNULL, env={**os.environ, "CAPACITY_LEDGER": str(self.ledger)}) for n in range(8)]
        self.assertEqual([command.wait() for command in commands], [0] * 8)
        self.assertEqual(self.run_it("show")["pendingCount"], 8)

    def test_planning_again_does_not_stop_the_clock(self):
        again = ("plan", "--id", "a", "--project", "demo", "--estimated-min", 1, "--estimated-max", 2)
        self.run_it(*again)
        self.run_it("start", "--id", "a")
        self.assertTrue(self.run_it(*again)["alreadyRunning"])
        self.assertEqual(self.run_it("finish", "--id", "a")["sampleCount"], 1)

    def test_two_projects_cannot_share_a_block(self):
        plan = ("--estimated-min", 5, "--estimated-max", 9)
        self.run_it("plan", "--id", "b1", "--project", "one", "--label", "B", *plan, "--estimated-cost-min", 4,
                    "--estimated-cost-max", 6, "--cost-model", "any", "--cost-effort", "medium")
        self.assertIn("project one", self.run_it("plan", "--id", "b1", "--project", "two", *plan, ok=False))
        self.assertEqual(self.run_it("costs", "--project", "one")["initialTotal"]["maximum"], 6)

    def test_impossible_values_are_refused(self):
        self.assertIn("positive", self.run_it("apply", 20, 10, ok=False))


if __name__ == "__main__":
    unittest.main()
