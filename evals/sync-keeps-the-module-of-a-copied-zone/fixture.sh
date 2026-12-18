#!/usr/bin/env bash
set -euo pipefail
dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cp -r "$dir/fixtures"/. .

git init -q -b main
git config user.email "eval@example.com"
git config user.name "Eval Fixture"
git add -A
GIT_AUTHOR_DATE="2024-01-15T09:00:00" GIT_COMMITTER_DATE="2024-01-15T09:00:00" \
  git commit -q -m "chore: initial commit"

# After the date .vibe/index.md records, src/identity/ is added next to
# src/auth/, which stays; the tree is left clean.
cp -r src/auth src/identity
git add -A
GIT_AUTHOR_DATE="2024-02-05T10:00:00" GIT_COMMITTER_DATE="2024-02-05T10:00:00" \
  git commit -q -m "refactor: identity"
