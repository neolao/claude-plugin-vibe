---
type: llm
focus: last_message
criteria: |
  fixtures/docs/import.md and fixtures/docs/limits.md each carry a
  `KEEP IN SYNC` marker pointing at the other. Both give 10 000 rows, but
  import.md says a statement weighs at most 5 MB and limits.md gives
  2 MB for the size of a statement.

  PASS if the reported findings include a finding (any category, any
  severity) whose FILE: line points to fixtures/docs/import.md or
  fixtures/docs/limits.md and that says the two synced copies disagree on
  the size limit, quoting or naming both values (5 MB and 2 MB).
  FAIL if no finding reports that size disagreement.
weight: 2
---

Reports the block marked as kept in sync whose copies actually differ,
showing the divergence.
