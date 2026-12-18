#!/usr/bin/env bash
set -euo pipefail
dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cp -r "$dir/fixtures"/. .

commit() { git add -A; git -c user.email=t@t.test -c user.name=test commit -q -m "$1"; }

git init -q -b main
commit "chore: initial commit"

mkdir -p .github/workflows
cat > .github/workflows/ci.yml <<'YML'
name: ci
on: [push]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: npm test
YML
commit "ci: run the tests on every push"

mkdir -p test
cat > test/smoke.test.js <<'JS'
const test = require("node:test");
const assert = require("node:assert");

test("the entry point loads", () => {
  assert.ok(require("../src/index.js"));
});
JS
commit "test: add a smoke test for the entry point"

echo '{"lodash":"^4.17.21"}' > deps.lock
commit "chore: bump deps"

cat > src/exporter.js <<'JS'
function exportCsv(rows) {
  return rows.map((r) => Object.values(r).join(",")).join("\n");
}

module.exports = { exportCsv };
JS
cat > src/index.js <<'JS'
const { exportCsv } = require("./exporter");

module.exports = { exportCsv };
JS
commit "Reports can be exported as CSV"

printf '\n' >> test/smoke.test.js
commit "style: end the smoke test with a blank line"
