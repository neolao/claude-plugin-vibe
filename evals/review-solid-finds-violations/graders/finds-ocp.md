---
type: llm
focus: last_message
criteria: |
  fixtures/app.py branches on the same notification channels (`"email"`,
  `"sms"`, `"slack"`) in two places: the `if`/`elif` chain of
  `NotificationSender.send` and the `if` chain of `delivery_cost_cents`.

  PASS if the reported findings include an `O` (or clearly equivalent OCP)
  finding on the channel dispatch of `NotificationSender.send`, of
  `delivery_cost_cents`, or of both, saying that adding a new channel
  requires editing this existing code.
  FAIL if no finding flags the channel dispatch as an OCP violation.
weight: 1
---

Reports the channel chain repeated in `NotificationSender.send` and
`delivery_cost_cents` as an `O` finding.
