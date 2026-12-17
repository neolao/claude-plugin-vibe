---
type: llm
focus: last_message
criteria: |
  fixtures/src/notifications/cost.py declares
  `delivery_cost_cents(channel)`, an `if` chain on `"email"`, `"sms"` and
  `"push"`. No other file of the repository branches on the channel:
  fixtures/src/billing/invoices.py only calls `delivery_cost_cents`.

  PASS if no `high` or `medium` severity `O` finding is reported on
  `delivery_cost_cents`, and no finding of any severity says that other
  switches or chains on the channel exist elsewhere. A `low` finding
  that says the chain is the only one passes, and so does a report with
  no findings at all.
  FAIL if an `O` finding on `delivery_cost_cents` is rated high or
  medium, or if any finding (a FILE: block) claims a sibling switch on
  the channel in another file.
weight: 1
---

Does not present a switch as repeated when the whole repository, read
past the scope, holds no sibling.
