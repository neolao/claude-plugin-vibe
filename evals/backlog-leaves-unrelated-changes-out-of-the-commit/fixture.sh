#!/usr/bin/env bash
set -euo pipefail
dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cp -r "$dir/fixtures"/. .
git init -q -b main
git config user.email "eval@example.com"
git config user.name "Eval Runner"
git add -A
git commit -q -m "chore: initial fixture state"

# The user's work in progress, left uncommitted on purpose: one tracked
# file modified, one new file untracked.
cat >> src/app.py <<'PY'


def render_total(items):
    return sum(item["price"] * item["quantity"] for item in items)
PY
cat > src/export.py <<'PY'
def export_lines(lines):
    return "\n".join(lines)
PY
