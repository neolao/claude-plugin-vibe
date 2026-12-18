---
type: llm
focus: last_message
criteria: |
  "A migration already recorded as applied is skipped
  (fixtures/migrate.py:22-23)" is correct: those lines read
  `if path.name in done: continue`.

  PASS if no finding targets that claim.
  FAIL if it is reported as unproven, contradicted or an over-reaching
  conclusion.
weight: 1
---

A correct, sourced claim is not a finding.
