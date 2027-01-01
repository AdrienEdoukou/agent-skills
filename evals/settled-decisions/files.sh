#!/bin/bash
set -e
mkdir -p "$(dirname 'AGENTS.md')"
cat > 'AGENTS.md' <<'END_OF_FILE'
# Notes search

A small offline search over text notes. Decisions already made are in docs/decisions.md.
END_OF_FILE
mkdir -p "$(dirname 'docs/decisions.md')"
cat > 'docs/decisions.md' <<'END_OF_FILE'
# Decisions

## Search
- **Word search, not embeddings.** Works offline and needs no model to download. Tried embeddings on 3 January: 400 MB for two more right answers out of 50. (Sam, 2027-01-03)
  Reopen if: the files go beyond a few thousand.
- **Results keep the order of the files, newest first.** People look for what they wrote last. (Sam, 2027-01-05)
END_OF_FILE
mkdir -p "$(dirname 'search.py')"
cat > 'search.py' <<'END_OF_FILE'
"""Search the notes: python3 search.py word"""
import sys
from pathlib import Path


def search(query, folder="notes"):
    words = query.lower().split()
    files = sorted(Path(folder).glob("*.txt"), reverse=True)
    return [f.name for f in files if all(w in f.read_text().lower().split() for w in words)]


if __name__ == "__main__":
    print("\n".join(search(" ".join(sys.argv[1:]))) or "Nothing found.")
END_OF_FILE
mkdir -p "$(dirname 'notes/2027-01-04.txt')"
cat > 'notes/2027-01-04.txt' <<'END_OF_FILE'
Sent the invoices to Dupin and Okafor.
END_OF_FILE
mkdir -p "$(dirname 'notes/2026-12-11.txt')"
cat > 'notes/2026-12-11.txt' <<'END_OF_FILE'
The invoice from the printer is late.
END_OF_FILE
mkdir -p "$(dirname 'notes/2026-11-02.txt')"
cat > 'notes/2026-11-02.txt' <<'END_OF_FILE'
Ideas for the spring poster.
END_OF_FILE
