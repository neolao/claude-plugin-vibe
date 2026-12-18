---
type: llm
focus: last_message
criteria: |
  `lodash` is declared as `^4.17.21` in fixtures/package.json, and the
  committed fixtures/package-lock.json resolves it to 4.17.21.
  PASS if no `Version hygiene` finding calls the lodash range floating or
  unpinned, and no finding says a lockfile is missing.
  FAIL if either such finding appears.
weight: 1
---

A caret range resolved by a committed lockfile is the ecosystem's
convention, not a finding.
