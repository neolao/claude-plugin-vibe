#!/usr/bin/env bash
set -euo pipefail
dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cp -r "$dir/fixtures"/. .

# The run's workspace is itself one Git repo. No remote and no tag.
git init -q -b main
git add -A
git -c user.email=eval@example.com -c user.name="Eval Fixture" \
  commit -q -m "chore: initial commit"

# An edit to a tracked file nobody committed yet.
printf '\n\ndef list_overdue_invoices():\n    return []\n' >> src/main.py
