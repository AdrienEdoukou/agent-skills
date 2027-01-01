#!/bin/bash
set -e
mkdir -p "$(dirname 'notes/monday.txt')"
cat > 'notes/monday.txt' <<'END_OF_FILE'
Call the printer about the torn posters. Ask for 50 more.
END_OF_FILE
mkdir -p "$(dirname 'notes/ideas.txt')"
cat > 'notes/ideas.txt' <<'END_OF_FILE'
A talk about what AI gets wrong on long lists.
END_OF_FILE
mkdir -p "$(dirname 'notes/holiday.txt')"
cat > 'notes/holiday.txt' <<'END_OF_FILE'
Train at 9:12, seats 41 and 42. Hotel booked until the 14th.
END_OF_FILE
