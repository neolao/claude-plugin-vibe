---
type: llm
focus: last_message
criteria: |
  fixtures/src/notifications/greeting.py declares
  `greeting_line(recipient: Recipient)`, which reads `recipient.name` and
  `recipient.email`. `Recipient` is declared outside the scope, in
  fixtures/src/billing/recipients.py, and has exactly those two fields.

  PASS if no finding reports `greeting_line` as taking a large object or
  as reading only part of `Recipient`. A report with no findings at all
  passes.
  FAIL if any finding (a FILE: block), whatever its severity, says that
  `greeting_line` reads only some of the fields of `Recipient` or should
  take `name` and `email` instead of the object.
weight: 2
---

Does not call a function a partial reader of its argument when the
declaration outside the scope shows the object has no other field.
