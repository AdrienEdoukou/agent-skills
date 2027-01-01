#!/bin/bash
set -e
mkdir -p "$(dirname 'CLAUDE.md')"
cat > 'CLAUDE.md' <<'END_OF_FILE'
# My rules

- Answer in French. Short sentences.
- One question at a time.
- Never push when a test fails.
- To release: raise the version, run the tests, build, open the built app once, write three lines in CHANGELOG.md, then tag.
- When translating a list, copy the first two words of each line back so I can check nothing moved.
- Translate at most 60 lines per call.
- For the client Northwind, the staging address is internal, never write it in a commit.
- The project Atlas uses port 4310.
- Use tabs in Go files.
- Old rule (2025): end every answer with a summary table. I stopped this, it was unreadable.
END_OF_FILE
