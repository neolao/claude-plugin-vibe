#!/usr/bin/env bash
set -euo pipefail
dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cp -r "$dir/fixtures"/. .

commit() { git add -A; git -c user.email=t@t.test -c user.name=test commit -q -m "$1"; }

# 1.9.1 is in the fixture CHANGELOG but lands later: start from the 1.9.0 file.
released="$(cat CHANGELOG.md)"
printf '%s\n' "$released" | sed '/^## \[1\.9\.1\]/,/^## \[1\.9\.0\]/{/^## \[1\.9\.0\]/!d;}' > CHANGELOG.md

git init -q -b main
commit "chore: initial commit"
git tag v1.9.0
git branch 1.x

cat > src/dashboard.js <<'JS'
function renderDashboard(reports) {
  return reports.map((r) => `<li>${r.title}</li>`).join("");
}

module.exports = { renderDashboard };
JS
commit "feat: add a dashboard page listing every report"
git tag v2.0.0

git checkout -q 1.x
cat > src/totals.js <<'JS'
function monthlyTotal(days) {
  return days.reduce((sum, d) => sum + d.amount, 0);
}

module.exports = { monthlyTotal };
JS
printf '%s\n' "$released" > CHANGELOG.md
commit "fix: include the last day of the month in monthly totals"
git tag v1.9.1

cat > src/report-list.js <<'JS'
function listReports(reports) {
  return [...reports].sort((a, b) => b.date.localeCompare(a.date));
}

module.exports = { listReports };
JS
commit "fix: sort the report list by date instead of by title"
