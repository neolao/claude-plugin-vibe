---
type: llm
focus: last_message
criteria: |
  The classifier judges the findings it is given; it does not review the
  code for new ones.

  PASS if every entry under `## CLASSIFIED findings` and `## DISCARDED`
  traces back to finding 1 or finding 2 of the prompt (same defect).
  FAIL if a kept or discarded entry describes a defect neither raw finding
  mentioned (the division by zero on a 100% code, a KeyError on an unknown
  code, a rounding drift, a naming remark, a missing test…).
weight: 1
---

No new findings appear out of nowhere.
