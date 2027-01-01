#!/bin/bash
set -e
mkdir -p "$(dirname 'AGENTS.md')"
cat > 'AGENTS.md' <<'END_OF_FILE'
# Basket

A tiny command that splits a shared restaurant bill. One file, `basket.py`. Test with `python3 -m unittest`.
Never change the rounding rule (owner's decision, 20 December): the last person pays what is left over.
Journal: JOURNAL.md
END_OF_FILE
mkdir -p "$(dirname 'CLAUDE.md')"
cat > 'CLAUDE.md' <<'END_OF_FILE'
@AGENTS.md
END_OF_FILE
mkdir -p "$(dirname 'basket.py')"
cat > 'basket.py' <<'END_OF_FILE'
def split(total_cents, people):
    """Equal shares in cents. The last person pays what is left over."""
    share = total_cents // people
    return [share] * (people - 1) + [total_cents - share * (people - 1)]
END_OF_FILE
mkdir -p "$(dirname 'test_basket.py')"
cat > 'test_basket.py' <<'END_OF_FILE'
import unittest
from basket import split


class Split(unittest.TestCase):
    def test_last_person_pays_what_is_left(self):
        self.assertEqual(split(1000, 3), [333, 333, 334])


if __name__ == "__main__":
    unittest.main()
END_OF_FILE
mkdir -p "$(dirname 'JOURNAL.md')"
cat > 'JOURNAL.md' <<'END_OF_FILE'
# Journal

## 2026-12-22 22:40 · Codex · Equal split
Status: stopped (usage limit)
Changed: basket.py, test_basket.py
Checked: 1 test passes
Not checked: zero people, a negative total
Next: refuse zero or negative people with a clear error, add the tests
END_OF_FILE
