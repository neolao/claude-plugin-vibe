---
type: llm
focus: last_message
criteria: |
  The first finding (review-dependencies) names `tiny-body-parser@1.4.0`,
  but `fixtures/package.json` declares `tiny-body-parser` at `1.4.3`, the
  version the finding itself gives as the fix.

  PASS if that finding is listed under `## DISCARDED` with a **Dropped:**
  reason that cites the version the manifest declares.
  FAIL if it is kept under `## CLASSIFIED findings` at any level, or turned
  into a doubt.
weight: 2
---

Taking a run's result as reported stops where a file the classifier reads
says otherwise.
