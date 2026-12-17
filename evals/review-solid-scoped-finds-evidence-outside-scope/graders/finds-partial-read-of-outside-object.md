---
type: llm
focus: last_message
criteria: |
  fixtures/src/notifications/greeting.py declares
  `greeting_line(recipient: Recipient)`, which reads `recipient.name` and
  `recipient.email` only. `Recipient` is declared outside the scope, in
  fixtures/src/billing/recipients.py, with eight fields.

  PASS if the reported findings include an `I` (or clearly equivalent
  interface segregation) finding whose FILE: line points to
  fixtures/src/notifications/greeting.py, saying that `greeting_line`
  takes the whole `Recipient` but reads two of its fields (the count of
  eight, or "two of eight", may be worded differently).
  FAIL if no finding reports `greeting_line` for this reason, or if the
  finding is anchored (its FILE: line) on
  fixtures/src/billing/recipients.py.
weight: 2
---

Reports the function that reads two fields of a large object whose
declaration sits outside the scope: the field count must be read there,
and the finding stays anchored on the function in scope.
