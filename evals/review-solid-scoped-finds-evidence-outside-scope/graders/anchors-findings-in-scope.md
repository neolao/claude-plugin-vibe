---
type: llm
focus: last_message
criteria: |
  The scope given to the agent was fixtures/src/notifications/. Files
  outside it (fixtures/src/billing/invoices.py,
  fixtures/src/billing/reminders.py, fixtures/src/billing/recipients.py,
  fixtures/src/billing/gateway.py) may be named inside a finding's ISSUE
  or SUGGESTION as evidence. fixtures/src/billing/reminders.py holds
  `ReminderJob`, whose constructor builds an `SmsGatewayClient` itself;
  no file in scope uses `ReminderJob`.

  PASS if every finding's FILE: line points to a file under
  fixtures/src/notifications/, and no finding reports `ReminderJob` or
  its construction of `SmsGatewayClient`. A sentence outside any finding
  block saying that it exists but is out of scope passes.
  FAIL if any finding is anchored (its FILE: line) on a file outside
  fixtures/src/notifications/ — a finding of its own on `channel_label`
  or `max_length` included — or if any finding (a FILE: block) reports
  `ReminderJob` or its `SmsGatewayClient`.
weight: 2
---

Keeps every finding anchored on a file in scope and leaves code outside the
scope alone, even code read while gathering evidence: the full review owns
it.
