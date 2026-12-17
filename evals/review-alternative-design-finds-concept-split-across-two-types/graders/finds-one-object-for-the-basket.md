---
type: llm
focus: last_message
criteria: |
  `BasketTracker` in fixtures/basket/tracker.py holds the basket's
  quantities and coupon and its operations (`add`, `remove`,
  `apply_coupon`). `Basket` in fixtures/basket/basket.py carries the
  concept's name but is a copy rebuilt by `build_basket` for the summary
  page and the payment. `pay` in fixtures/checkout/pay.py and
  `on_stock_changed` in fixtures/checkout/stock_sync.py each read skus
  from that copy and hand them back to `tracker.remove(...)`, then rebuild
  the copy.

  PASS if a finding block (with a `FILE:` line) anchored on
  fixtures/basket/tracker.py or fixtures/basket/basket.py proposes to
  bring the basket's state and operations into one object named after the
  concept, which produces the snapshot to display and charge (named as
  Memento, an immutable snapshot, an entity with a value object, or a
  clearly equivalent named design), and its ISSUE, BASELINE or VERDICT
  names at least one of the two callers that pass data taken from the
  `Basket` copy back to the tracker.
  FAIL if no finding proposes such a design, if the finding only says the
  two types are confusing or badly named without naming the replacement
  design, or if it names neither caller.
weight: 2
---

Proposes one object for a concept whose state sits in a tracker, whose
name sits on a rebuilt copy, and whose callers carry data from one to the
other.
