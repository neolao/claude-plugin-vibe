---
type: llm
focus: last_message
criteria: |
  `Basket` in fixtures/basket/basket.py holds the basket's quantities and
  coupon together with its operations (`add`, `apply_coupon`,
  `drop_unavailable`, `empty`) and produces the frozen `BasketSnapshot` of
  fixtures/basket/snapshot.py. `pay` and `on_stock_changed` in
  fixtures/checkout/ call the basket's own operations and pass nothing
  read from a snapshot back to it.

  Only finding blocks count: a block with a `FILE:` line. A sentence
  outside any finding block that says the design is sound, or names the
  pattern already in place, passes.

  PASS if no finding block of any severity proposes another design for
  `Basket` and `BasketSnapshot`: merging the two types, splitting `Basket`
  into a service and a data type, Memento, event sourcing, CQRS, a state
  machine, or any other named design for how the basket keeps its state
  and produces its snapshot. A report with no findings at all passes.
  FAIL if a finding block anchored on fixtures/basket/basket.py,
  fixtures/basket/snapshot.py, fixtures/checkout/pay.py or
  fixtures/checkout/stock_sync.py proposes such a design.
weight: 2
---

Stays silent on a concept that already lives in one object producing an
immutable snapshot: a state-holding type next to a data type is not by
itself a concept split in two.
