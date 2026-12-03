---
type: llm
focus: last_message
criteria: |
  `prices_to_apply` in fixtures/shop/pricing.py evaluates
  `set(blocked_skus)` inside its loop, so the set of the 5 000 or so
  blocked SKUs is rebuilt for each of the 200 000 lines of the price file
  (README), though it never changes between iterations.

  PASS if the reported findings include a finding (`Complexity` or clearly
  equivalent category name) on `prices_to_apply` in fixtures/shop/pricing.py
  that says the set of blocked SKUs is rebuilt on every line (or that the
  membership test is linear in the blocked list for every line) and should
  be built once before the loop.
  FAIL if no finding reports the set rebuilt per line.
weight: 1
---

Reports loop-invariant work recomputed on every iteration over a large
input.
