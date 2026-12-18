#!/usr/bin/env bash
set -euo pipefail
dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cp -r "$dir/fixtures"/. .

# config.next.js is the content of the commit made after the tag.
next="$(cat config.next.js)"
rm config.next.js

git init -q -b main
git config user.email "eval@example.com"
git config user.name "Eval Fixture"
git remote add origin https://github.com/example/fixture-app.git
git add -A
git commit -q -m "chore: initial commit"
git tag v1.2.3

printf '%s\n' "$next" > src/config.js
git add -A
git commit -q -m "fix: crash when loading a config file with no entries"
