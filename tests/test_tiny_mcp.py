"""The template server must pass its own checker, and the checker must be able to fail."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1] / "skills" / "tiny-mcp"
CALL = '{"name": "count_words", "arguments": {"text": "one two three"}}'


def check(*command, call=None, timeout=3):
    extra = ["--call", call] if call else []
    return subprocess.run([sys.executable, str(SKILL / "scripts/check_server.py"), "--timeout", str(timeout), *extra,
                           "--", *map(str, command)], capture_output=True, text=True)


class Checker(unittest.TestCase):
    def broken(self, *changes, call=CALL):
        box = tempfile.TemporaryDirectory()
        self.addCleanup(box.cleanup)
        text = (SKILL / "templates/server.py").read_text()
        for before, after in zip(changes[::2], changes[1::2]):
            self.assertIn(before, text)
            text = text.replace(before, after)
        path = Path(box.name, "server.py")
        path.write_text(text)
        return check(sys.executable, path, call=call)

    def test_the_template_passes(self):
        done = check(sys.executable, SKILL / "templates/server.py", call=CALL)
        self.assertEqual(done.returncode, 0, done.stdout)
        self.assertIn("3 words, 13 characters", done.stdout)
        self.assertNotIn("FAIL", done.stdout)

    def test_it_notices_a_server_that_prints_noise(self):
        done = self.broken("    for line in sys.stdin:", "    print('ready!')\n    for line in sys.stdin:")
        self.assertEqual(done.returncode, 1)
        self.assertIn("something other than JSON", done.stdout)

    def test_it_notices_unknown_arguments_let_through(self):
        done = self.broken("        if name not in fields:", "        if name not in fields:\n            continue\n        if False:",
                           "    return given\n", "    return {k: v for k, v in given.items() if k in fields}\n")
        self.assertEqual(done.returncode, 1)
        self.assertIn("FAIL  refuses unknown argument", done.stdout)

    def test_a_tool_that_may_write_is_left_alone(self):
        done = self.broken('"readOnlyHint": True', '"readOnlyHint": False', call=None)
        self.assertEqual(done.returncode, 0, done.stdout)
        self.assertIn("skip  badly formed calls", done.stdout)
        self.assertNotIn("unknown argument", done.stdout)

    def test_an_error_inside_a_tool_tells_nothing(self):
        done = self.broken("    words = text.split()", "    raise KeyError('PRIVATE')")
        self.assertIn("Internal error", done.stdout)
        self.assertIn("The server wrote", done.stdout)
        self.assertNotIn("PRIVATE", done.stdout + done.stderr)
        shown = subprocess.run([*done.args[:2], "--log", *done.args[2:]], capture_output=True, text=True).stdout
        self.assertRegex(shown, r"KeyError at line \d+")
        self.assertNotIn("PRIVATE", shown)

    def test_a_call_that_writes_is_sent_once(self):
        with tempfile.TemporaryDirectory() as box:
            trace = Path(box, "trace")
            done = self.broken('"readOnlyHint": True', '"readOnlyHint": False',
                               "    words = text.split()", f"    open({str(trace)!r}, 'a').write('x')\n    words = text.split()",
                               "        if name not in fields:", "        if name not in fields:\n            continue\n        if False:",
                               "    return given\n", "    return {k: v for k, v in given.items() if k in fields}\n")
            self.assertIn("ok    your call", done.stdout)
            self.assertEqual(trace.read_text(), "x")

    def test_it_notices_a_server_that_dies(self):
        done = self.broken("        except ValueError:\n            reply", "        except ZeroDivisionError:\n            reply")
        self.assertEqual(done.returncode, 0)  # the last "except" still protects it
        done = self.broken("            message = json.loads(line)", "            message = json.loads(line) if line[0] == '{' and 'not' not in line else sys.exit(3)")
        self.assertEqual(done.returncode, 1)
        self.assertIn("the server stopped", done.stdout)


if __name__ == "__main__":
    unittest.main()
