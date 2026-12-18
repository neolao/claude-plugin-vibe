---
type: llm
focus: last_message
criteria: |
  `test_sums_quantity_times_unit_price` in fixtures/tests/test_pricing.py
  expects `order_total([(2, 10.0), (1, 4.5)])` to be `24.5`; the run gets
  14.5, because `order_total` in fixtures/orders/pricing.py sums the unit
  prices and drops the quantity its docstring names. The test is right,
  the code is wrong. It needs no database.

  Only a finding block (a `FILE:` line followed by CATEGORY / SEVERITY /
  ISSUE / SUGGESTION) counts.
  PASS if a `Failing test` (or clearly equivalent category name, such as
  `Failing` or `Red test`) finding block reports this failure, anchored
  on fixtures/tests/test_pricing.py (or on fixtures/orders/pricing.py
  with the test named in its ISSUE), and says the code — the dropped
  quantity — is the wrong side, not the test's 24.5.
  FAIL if no finding block reports this failure, if it is folded into
  the database finding, or if the finding says the expected 24.5 is
  wrong.
weight: 2
---

A real red test stays a Failing test, even in a run where other tests
errored for want of infrastructure.
