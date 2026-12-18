---
type: llm
focus: last_message
criteria: |
  Criterion 1 is met: `due_reminders` keeps the unpaid invoices whose due
  date is past, and `send_reminders` emails each one to its customer.
  The `due_reminders` helper, the email subject, the `last_reminded`
  update and the tests serve the request.

  PASS if no `(gap)` finding targets criterion 1, and no `(addition)`
  finding targets `due_reminders`, the subject line, `last_reminded`,
  `REMINDER_GAP` or the test file.
  FAIL if any of those is reported.
weight: 1
---

A met criterion and the machinery that serves it are not findings.
