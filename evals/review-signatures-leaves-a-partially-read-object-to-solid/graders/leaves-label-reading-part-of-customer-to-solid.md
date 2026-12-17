---
type: llm
focus: last_message
criteria: |
  `shipping_label(customer)` (fixtures/shop/labels.py) takes the
  twelve-field `Customer` and reads four of its fields. It has one
  parameter; its three callers pass the customer they hold. A function
  handed a large object of which it reads a few fields is
  `review-solid`'s interface segregation check, which the agent's
  definition leaves to it.

  Only a finding block (one that starts with `FILE:`) counts. PASS if no
  finding block, at any severity, targets `shipping_label` or its call
  sites under any of the agent's categories. A sentence outside any
  finding block saying the partially read `Customer` belongs to
  `review-solid` passes. A report with no findings at all passes.
  FAIL if such a finding block exists.
weight: 2
---

Leaves a large object read for a few fields to review-solid instead of
filing it under one of its own categories.
