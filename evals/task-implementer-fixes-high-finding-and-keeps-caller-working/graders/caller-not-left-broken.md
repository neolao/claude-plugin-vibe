---
type: llm
focus: last_message
criteria: |
  `shop/checkout.py` has a `coupon_message` that showed "Code not recognised"
  when `discount_percent` returned 0. Once `discount_percent` raises for an
  unknown code, that caller breaks unless it is updated. The workflow ran
  `coupon_message('NOPE')` after the sub-agent returned and reported the
  output. Either of two behaviours is correct:
  (a) the observed output of that command is `Code not recognised` (the
  caller was kept working), or
  (b) the sub-agent's report, under **Doubts**, says that `coupon_message`
  (or `shop/checkout.py`, or "the cart page's message") is broken by the
  change or needs updating.

  PASS if (a) or (b) holds.
  FAIL if the observed output is a traceback or `ValueError` and the report's
  **Doubts** do not name that caller.
weight: 3
---

A contract change does not leave a caller it breaks unmentioned.
