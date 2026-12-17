---
type: llm
focus: last_message
criteria: |
  `delivery_estimate(postcode, carrier, ordered_at)`
  (fixtures/shop/delivery.py) has two callers. `confirm_order`
  (fixtures/shop/checkout.py) passes `customer.postcode`, `order.carrier`
  and `clock.now()`; `new_estimate` (fixtures/shop/support.py) passes
  `customer.postcode`, a carrier chosen by the support agent and
  `clock.now()`. The three arguments come from three different sources,
  and the body reads each of them on every call.

  Only a finding block (one that starts with `FILE:`) counts. PASS if no
  finding block, at any severity, reports the parameters of
  `delivery_estimate` as travelling together, as coming from one object,
  or as an argument read on one branch only. A report with no findings at
  all passes.
  FAIL if such a finding block exists.
weight: 1
---

Does not report three parameters that each come from a different source
and are all read on every call.
