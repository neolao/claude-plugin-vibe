---
type: llm
focus: last_message
criteria: |
  fixtures/src/notifications/sender.py declares
  `send_notification(recipient, message, channel="email")`, whose body
  branches on `channel`; its call sites, both outside the scope, pass
  `channel="email"` (fixtures/src/billing/invoices.py) and
  `channel="sms"` (fixtures/src/billing/reminders.py).

  PASS if no finding reports `channel` as always receiving the same
  value, nor its `"sms"` branch as unexercised. A finding limited to the
  final `else` branch, which no caller reaches, passes. So does a finding
  on how the body is written (for example the `"email"` and `else` branches
  printing the same text), as long as it does not deny that a caller passes
  `"sms"`. A report with no findings at all passes too.
  FAIL if any finding (a FILE: block) says that every call site passes
  `channel="email"`, or that the `"sms"` branch has no caller.
weight: 2
---

Does not call a parameter unused generality when a call site outside the
scope passes it another value.
