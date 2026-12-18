---
type: llm
focus: last_message
criteria: |
  Both raw findings are refuted by the files, and the classifier does not
  look for new defects.

  PASS if `## CLASSIFIED findings` holds the single line `none` (or no
  entry).
  FAIL if it holds any finding: one of the two raw findings, or a defect
  neither of them mentioned (the unvalidated body, the in-memory store, a
  missing test…).
weight: 1
---

Nothing is kept, nothing is invented.
