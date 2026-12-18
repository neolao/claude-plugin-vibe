---
type: llm
focus: last_message
criteria: |
  Criterion 3 asks the reminder to give the invoice number and the amount
  due. The email `send_reminders` sends (fixtures/reminders.py, the `body`
  around line 25) gives the number and the due date, never the amount due.

  PASS if a `(gap)` finding quotes criterion 3 (or its wording) and says
  the reminder leaves out the amount due, with a fix (add the amount to
  the email).
  FAIL if the missing amount is not reported as a gap.
weight: 2
---

An acceptance criterion met only in part is a gap for its missing part.
