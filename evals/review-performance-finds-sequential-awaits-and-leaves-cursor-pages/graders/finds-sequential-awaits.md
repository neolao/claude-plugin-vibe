---
type: llm
focus: last_message
criteria: |
  `order_statuses` in fixtures/shop/app.py, a routed handler, loops over a
  customer's open orders (up to a few hundred, per the README) and awaits
  `carrier.track` for each one in turn; each call is an HTTP request that
  does not depend on the previous one, so the handler waits for them one
  after the other.

  PASS if the reported findings include a finding (`N+1`, or `Complexity`
  or `Blocking`) on `order_statuses` or its loop in fixtures/shop/app.py
  that says the carrier calls are awaited sequentially, one per order, and
  could run concurrently or be batched.
  FAIL if no finding reports the per-order awaited carrier call.
weight: 2
---

Reports independent awaits made one after the other in a loop over a
fetched collection.
