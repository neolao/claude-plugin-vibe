#!/usr/bin/env bash
set -euo pipefail
dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cp -r "$dir/fixtures/." .

git init -q -b main
git config user.email "eval@example.com"
git config user.name "Eval Fixture"
git add -A
git commit -q -m "chore: initial tiny-lib scaffold"

# The user's own scratch notes, never added to the repository.
cat > notes.txt <<'TXT'
Call with the docs team on Thursday.
TXT
