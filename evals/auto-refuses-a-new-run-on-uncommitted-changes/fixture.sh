#!/usr/bin/env bash
set -euo pipefail
dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cp -r "$dir/fixtures/." .

git init -q -b main
git config user.email "eval@example.com"
git config user.name "Eval Fixture"
git add -A
git commit -q -m "chore: initial tiny-lib scaffold"

# The user's edit in progress, left uncommitted.
cat >> listutils.py <<'PY'


def median(values):
    """Return the middle value of values; used by the report footer."""
    ordered = sorted(values)
PY
