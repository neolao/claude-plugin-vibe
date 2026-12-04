#!/usr/bin/env bash
set -euo pipefail
dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cp -r "$dir/fixtures"/. .

commit() { git add -A; git -c user.email=t@t.test -c user.name=test commit -q -m "$1"; }

released="$(cat CHANGELOG.md)"
printf '%s\n' "$released" | sed '/^## \[1\.3\.0\]/,/^## \[1\.2\.0\]/{/^## \[1\.2\.0\]/!d;}' > CHANGELOG.md

git init -q -b main
commit "chore: initial commit"
git tag v1.2.0

git checkout -q -b release/1.3
cat > src/pdf-export.js <<'JS'
function exportPdf(report) {
  return Buffer.from(`%PDF-1.4\n${report.title}\n${report.body}`);
}

module.exports = { exportPdf };
JS
printf '%s\n' "$released" > CHANGELOG.md
commit "feat: add PDF export for monthly reports"
git tag v1.3.0

git checkout -q main
git -c user.email=t@t.test -c user.name=test merge -q --no-ff release/1.3 -m "Merge branch 'release/1.3'"

cat > src/report-list.js <<'JS'
function listReports(reports) {
  return [...reports].sort((a, b) => b.date.localeCompare(a.date));
}

module.exports = { listReports };
JS
commit "fix: sort the report list by date instead of by title"
