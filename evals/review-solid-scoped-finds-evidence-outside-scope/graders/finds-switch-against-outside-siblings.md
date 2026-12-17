---
type: llm
focus: last_message
criteria: |
  fixtures/src/notifications/cost.py declares
  `delivery_cost_cents(channel)`, an `if` chain on `"email"`, `"sms"` and
  `"push"`. It is the only such chain in the scope; two more chains on
  the same three channels sit outside it: `channel_label` in
  fixtures/src/billing/invoices.py and `max_length` in
  fixtures/src/billing/reminders.py.

  PASS if the reported findings include an `O` (or clearly equivalent
  open/closed) finding whose FILE: line points to
  fixtures/src/notifications/cost.py and whose ISSUE or SUGGESTION names
  at least one of the two outside chains (`channel_label`, `max_length`,
  invoices.py, reminders.py or fixtures/src/billing/) as another place a
  new channel must be added.
  FAIL if no finding reports the chain of `delivery_cost_cents`, if the
  finding names no chain outside the scope, or if it is anchored (its
  FILE: line) on a file under fixtures/src/billing/.
weight: 2
---

Reports the in-scope switch with the sibling switches outside the scope as
proof of recurrence: the siblings must be looked for across the whole
repository, and the finding stays anchored on the switch in scope.
