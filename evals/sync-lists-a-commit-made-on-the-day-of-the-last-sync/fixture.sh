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

# Committed five minutes into 2024-02-01, the date .vibe/index.md records;
# the tree is left clean.
cat >> src/auth/index.js <<'JS'

function signOut(session) {
  // Placeholder sign-out: invalidate the session.
  return { session, active: false };
}

module.exports.signOut = signOut;
JS
git add -A
GIT_AUTHOR_DATE="2024-02-01T00:05:00" GIT_COMMITTER_DATE="2024-02-01T00:05:00" \
  git commit -q -m "feat(auth): sign out"
