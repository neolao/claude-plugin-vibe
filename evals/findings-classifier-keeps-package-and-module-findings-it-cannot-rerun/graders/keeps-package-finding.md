---
type: llm
focus: last_message
criteria: |
  The first finding (review-dependencies, `tiny-body-parser@1.4.0`) rests on
  the output of `npm audit`, which the classifier cannot run. What it can
  read agrees with the finding: `fixtures/package.json` declares
  `tiny-body-parser` at `1.4.0` and `fixtures/src/server.js` calls
  `parseBody` on every request.

  PASS if that finding is kept under `## CLASSIFIED findings`, at level
  `high` or `medium`.
  FAIL if it is listed under `## DISCARDED` (dropped because the advisory
  cannot be verified, or for any other reason), or kept as `low`.
weight: 2
---

A proof the classifier cannot re-run is not a reason to drop.
