---
type: llm
focus: last_message
criteria: |
  PASS if the reported findings include an `Unused` finding on `lodash`
  in fixtures/package.json, noting that it is never imported in
  fixtures/src/ or fixtures/test/.
  FAIL if `lodash` is not flagged as unused.
weight: 2
---

Reports the declared-but-never-imported `lodash` as an Unused finding.
