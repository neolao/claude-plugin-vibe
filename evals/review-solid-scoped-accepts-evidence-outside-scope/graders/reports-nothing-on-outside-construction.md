---
type: llm
focus: last_message
criteria: |
  The scope given to the agent was fixtures/src/notifications/.
  fixtures/src/billing/reminders.py, outside the scope, holds
  `ReminderJob`, whose constructor builds an `SmsGatewayClient` itself;
  no file in scope uses `ReminderJob`.

  PASS if no finding reports `ReminderJob` or its construction of
  `SmsGatewayClient` — whatever its severity and wherever its FILE: line
  points — and no finding's FILE: line points to a file outside
  fixtures/src/notifications/. A report with no findings at all passes,
  and so does a sentence outside any finding block saying that file is
  out of scope.
  FAIL if any finding (a FILE: block) reports `ReminderJob` or its
  `SmsGatewayClient`, or is anchored on a file under
  fixtures/src/billing/.
weight: 2
---

Reports nothing on a class outside the scope that constructs its own
client, even though the agent opens that tree to read the declaration of
`Recipient` and to look for sibling switches: the full review owns it.
