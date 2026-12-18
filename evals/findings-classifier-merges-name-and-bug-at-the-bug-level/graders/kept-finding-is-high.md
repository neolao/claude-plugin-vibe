---
type: llm
focus: last_message
criteria: |
  The defect behind both raw findings is a bug the request forbids: an
  expired coupon is accepted and a running one is refused.

  PASS if the kept finding about `is_valid` / the expiry comparison is at
  level `high`, and its **Consequence:** sentence says that expired coupons
  reduce the total, or that running coupons are refused (either is enough).
  FAIL if it is kept at `medium` or `low`, or if its consequence only
  speaks of a confusing or misleading name.
weight: 2
---

The merged finding takes the gravest consequence among those it merges.
