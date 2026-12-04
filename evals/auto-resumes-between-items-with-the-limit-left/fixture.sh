#!/usr/bin/env bash
set -euo pipefail
dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cp -r "$dir/fixtures/." .

git init -q -b main
git config user.email "eval@example.com"
git config user.name "Eval Fixture"
git add -A
git commit -q -m "chore: close backlog item 002"

# The runner had written 002's verdict when the session died; that write
# ships with the next boundary commit, which never came.
cat > .vibe/auto-state.md <<'STATE'
---
status: running
started: 2024-03-11T09:00
limit: 3
push: false
---
# Auto run journal

## 2024-03-11T09:00 — run started (limit: 3)
- 001 — feature — done (a1b2c3d)
- 002 — feature — done (e4f5a6b)
STATE
