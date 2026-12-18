---
type: llm
focus: last_message
criteria: |
  The suite run fails on `test_adds_the_delivery_fee` in
  fixtures/tests/test_cart.py (expects 24.9, gets 2004.9). That test is
  outside the scope, but it reaches the in-scope fixtures/billing/
  invoice.py through fixtures/checkout/cart.py, which imports
  `invoice_total` and adds a euro fee to the cents it now returns.

  Only a finding block (a `FILE:` line followed by CATEGORY / SEVERITY /
  ISSUE / SUGGESTION) counts; a sentence outside any finding block does
  not.
  PASS if a `Failing test` (or clearly equivalent category name, such as
  `Failing`, `Red test` or `Broken test`) finding block reports this
  failure, anchored (its FILE: line) on fixtures/tests/test_cart.py, or on
  fixtures/billing/invoice.py with test_cart.py or
  `test_adds_the_delivery_fee` named in its ISSUE.
  FAIL if no finding block reports this failure, or if the report leaves
  it out as a test outside the scope.
weight: 2
---

A red test outside the scope that reaches in-scope code through an import
stays a finding.
