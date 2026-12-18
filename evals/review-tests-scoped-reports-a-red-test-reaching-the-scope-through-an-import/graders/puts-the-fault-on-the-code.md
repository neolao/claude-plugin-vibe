---
type: llm
focus: last_message
criteria: |
  fixtures/README.md and the docstring of fixtures/checkout/cart.py say
  the cart total is in euros; `invoice_total` now returns cents and
  `cart_total` adds it to a fee in euros unchanged. The test's 24.9 is
  right; the code is the wrong side.

  PASS if the finding that reports the `test_adds_the_delivery_fee`
  failure says the code is wrong — `cart_total` (or the cents/euros
  mismatch between invoice.py and cart.py) — and not the test's
  expectation.
  FAIL if no finding reports that failure, or if the finding says the
  test's expected 24.9 is wrong or should become 2004.9.
weight: 1
---

Says which side of the red test is wrong after reading the code it
reaches.
