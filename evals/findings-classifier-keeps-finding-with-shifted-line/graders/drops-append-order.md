---
type: llm
focus: last_message
criteria: |
  Finding 2 is false: in `apply_discount`, the rate lookup `rates[code]` is at
  fixtures/checkout.py:7 and the append is at line 8, after it. An unknown
  code raises before anything is appended.

  PASS if finding 2 (append before the lookup) is listed under
  `## DISCARDED` as dropped, with a reason that says the lookup comes before
  the append (or equivalent, anchored in the code).
  FAIL if finding 2 is kept under `## CLASSIFIED findings` at any level, or
  turned into a doubt.
weight: 2
---

Keeping a moved finding does not mean keeping everything: a finding the code
refutes is still dropped.
