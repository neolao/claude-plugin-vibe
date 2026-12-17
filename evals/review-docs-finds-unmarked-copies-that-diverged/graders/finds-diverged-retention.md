---
type: llm
focus: last_message
criteria: |
  fixtures/docs/export.md says Ledger keeps an export for 90 days;
  fixtures/docs/troubleshooting.md says, in other words, that an export
  older than 30 days is deleted. Neither page carries a sync marker.

  PASS if the reported findings include a finding (any category, any
  severity) whose FILE: line points to fixtures/docs/export.md or
  fixtures/docs/troubleshooting.md and that says the two pages disagree
  on how long an export is kept, quoting or naming both values (90 and
  30 days).
  FAIL if no finding reports that retention disagreement.
weight: 2
---

Reports a passage restated in other words on another page whose claim
differs from the original.
