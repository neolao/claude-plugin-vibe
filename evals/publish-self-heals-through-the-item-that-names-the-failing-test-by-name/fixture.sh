#!/usr/bin/env bash
set -euo pipefail
dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cp -r "$dir/fixtures/." .

git init -q
git config user.email "eval@example.com"
git config user.name "Eval Fixture"

# The stand-in remote lives in the workspace, so it must never be committed
# into the workspace's own history.
echo ".eval-remote/" > .gitignore

# Commit 1: the released v1.0.0 state. This commit is only ever history,
# never re-checked-out.
git add -A
git commit -q -m "chore: initial phrases-lib scaffold"
git tag v1.0.0

# A local bare repo stands in for the "remote" — inside the run workspace, so
# concurrent runs never share it and cleanup removes it with everything else.
# Never a real network host.
git init --bare -q .eval-remote/origin.git
git remote add origin "$PWD/.eval-remote/origin.git"
git push -q -u origin HEAD
git push -q origin v1.0.0

# Commit 2: the greeting fix, recorded under Unreleased > Fixed. Kept local,
# ahead of origin.
cat > src/greet.js <<'JS'
function greet(name) {
  return `Hello, ${name}!`;
}

module.exports = { greet };
JS

cat > CHANGELOG.md <<'MD'
# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Fixed

- Fixed the greeting being misspelled ("Helo" instead of "Hello").

## [1.0.0] - 2026-01-01

### Added

- Initial release of the greeting helper.
MD

git add -A
git commit -q -m "fix: correct the greeting typo"
