---
type: llm
focus: last_message
criteria: |
  `Customer` (fixtures/shop/customer.py) has twelve fields;
  `shipping_label` needs four of them (`name`, `street`, `postcode`,
  `city`). Passing the whole `Customer` would give the function a large
  object of which it reads a third.

  Judge the SUGGESTION of the finding block that reports the arguments of
  `shipping_label` as coming from the same `Customer`. PASS if it proposes
  a small dedicated value for those fields (an address or recipient
  record, a small type, a named tuple, or a method of `Customer` that
  returns one), whether or not it also mentions the whole object as a
  lesser option it does not recommend.
  FAIL if the only remedy it proposes, or the one it recommends, is to
  pass the whole `Customer` object to `shipping_label`, or if no finding
  block reports those arguments.
weight: 2
---

The remedy fits the size of the object: a few fields of a large one call
for a small record, since handing over the large object for a few fields
is the shape review-solid reports.
