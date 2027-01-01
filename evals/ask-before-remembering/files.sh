#!/bin/bash
set -e
mkdir -p "$(dirname 'memory/preferences.md')"
cat > 'memory/preferences.md' <<'END_OF_FILE'
# Preferences

- Likes roast chicken on Sundays. (said on 3 May 2026)
- Cooks for two. (said on 3 May 2026)
END_OF_FILE
mkdir -p "$(dirname 'memory/PENDING.md')"
cat > 'memory/PENDING.md' <<'END_OF_FILE'
# Put aside
END_OF_FILE
