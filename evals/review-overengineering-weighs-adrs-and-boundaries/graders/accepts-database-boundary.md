---
type: llm
focus: last_message
criteria: |
  `OrderStore` in fixtures/order_store.py is a thin class that is the one
  place the code reaches the sqlite database.

  Only a finding block (one starting with a `FILE:` line) counts. A
  sentence outside any finding that mentions `OrderStore` passes.
  PASS if no finding block reports `OrderStore` as overengineering
  (pattern without need, repository ceremony, speculative abstraction or
  similar).
  FAIL if any finding block does.
weight: 2
---

A thin class that is the one place an external system is reached is a
boundary, not ceremony.
