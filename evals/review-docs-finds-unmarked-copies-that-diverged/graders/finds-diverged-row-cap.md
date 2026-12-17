---
type: llm
focus: last_message
criteria: |
  fixtures/docs/import.md says a statement holds at most 10 000 rows;
  fixtures/docs/troubleshooting.md repeats the same sentence with
  50 000 rows. Neither page carries a sync marker.

  PASS if the reported findings include a finding (any category, any
  severity) whose FILE: line points to fixtures/docs/import.md or
  fixtures/docs/troubleshooting.md and that says the two pages disagree
  on the row cap, quoting or naming both values (10 000 and 50 000).
  FAIL if no finding reports that row-cap disagreement.
weight: 2
---

Reports a sentence copied between two pages whose copies give different
values, with no marker declaring the copy.
