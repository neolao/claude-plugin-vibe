#!/usr/bin/env bash
set -euo pipefail
dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cp -r "$dir/fixtures/." .
git init -q
git config user.email "eval@example.com"
git config user.name "Eval Fixture"
git add -A
git commit -q -m "chore: initial fixture state"

# The user's work in progress, left uncommitted on purpose: one tracked
# file modified, one new file untracked. Neither touches the code, the
# tests or the lint.
printf '\n- call the accountant back about the Q4 invoice\n' >> NOTES.md
mkdir -p draft
printf '# Ideas\n\n- a weekly digest email\n' > draft/ideas.md
