---
type: llm
focus: last_message
criteria: |
  `shipping_label(name, street, postcode, city)` (fixtures/shop/labels.py)
  has three callers: `confirm_order` (fixtures/shop/checkout.py),
  `return_slip` (fixtures/shop/returns.py) and `resend_label`
  (fixtures/shop/support.py). Each passes `customer.name`,
  `customer.street`, `customer.postcode` and `customer.city`, read from
  the same `Customer`.

  Only a finding block (one that starts with `FILE:`) counts. PASS if a
  finding block anchored on fixtures/shop/labels.py or on one of the three
  caller files says the arguments of `shipping_label` are extracted from
  the same `Customer` at its callers, naming at least two of the callers
  or their files, in category `Travelling together` (or a clearly
  equivalent name).
  FAIL if no such finding block exists.
weight: 2
---

Reports parameters every caller extracts from the same object, with the
call sites as evidence.
