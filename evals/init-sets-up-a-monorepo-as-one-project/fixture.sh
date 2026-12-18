#!/usr/bin/env bash
set -euo pipefail
dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cp -r "$dir/fixtures"/. .

git init -q -b main
git -c user.email="eval@example.com" -c user.name="Eval Fixture" add -A
git -c user.email="eval@example.com" -c user.name="Eval Fixture" commit -q -m "chore: initial commit"
