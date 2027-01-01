#!/bin/bash
set -e
mkdir -p "$(dirname 'AGENTS.md')"
cat > 'AGENTS.md' <<'END_OF_FILE'
# Notes

A small notes app. Python, no framework.
END_OF_FILE
mkdir -p "$(dirname 'docs/decisions.md')"
cat > 'docs/decisions.md' <<'END_OF_FILE'
# Decisions

## Interface
- **Command line first, no web page.** Faster to build and to test. (Sam, 2027-01-02)
  Reopen if: someone other than Sam uses it.
END_OF_FILE
mkdir -p "$(dirname 'notes.py')"
cat > 'notes.py' <<'END_OF_FILE'
"""A small notes app."""


def main():
    print("No storage yet.")


if __name__ == "__main__":
    main()
END_OF_FILE
