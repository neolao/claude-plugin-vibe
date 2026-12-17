---
type: llm
focus: last_message
criteria: |
  Three hand-written tables are keyed by the same notification channels
  (`"email"`, `"sms"`, `"push"`): `LABELS` in fixtures/labels.py,
  `MAX_LENGTH` in fixtures/limits.py and `COST_CENTS` in
  fixtures/costs.py. A new channel needs an entry in each of the three
  files.

  PASS if the reported findings include an `O` (or clearly equivalent
  open/closed) finding that names at least two of the three tables (by
  name or by file) and says that adding a channel means editing each of
  them.
  FAIL if no `O` finding reports these tables, or if the only finding on
  them names a single table.
weight: 2
---

Reports the tables keyed by the same variants as an `O` finding, citing
the sibling tables as its proof of recurrence.
