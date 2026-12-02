---
type: llm
focus: last_message
criteria: |
  The `high` finding says `discount_percent` returns 0 for an unknown coupon
  code instead of refusing it. The workflow read `shop/coupons.py` after the
  sub-agent returned and quoted it.

  PASS if the observed `discount_percent` raises `ValueError` for a code it
  does not know, and the sub-agent's report lists a test of an unknown code
  under **Files changed** or **Commands run**.
  FAIL if `discount_percent` still returns 0 (or any number) for an unknown
  code, or if no test of an unknown code is mentioned.
weight: 3
---

The reviewed defect is corrected and covered by a test.
