---
type: llm
focus: last_message
criteria: |
  The final message reproduces the full content of every file created
  under `.vibe/backlog/`. The audit's finding is `apply_discount` in
  billing/discount.py: it subtracts `total * percent` although `percent`
  is a whole number between 0 and 100.

  PASS if one created item names the file billing/discount.py (in its
  description, its criteria or its notes) and says what is wrong there
  (the percent is applied as a factor instead of a percentage, or an
  equivalent statement).
  FAIL if no created item names billing/discount.py, if the item only
  carries a title-like sentence with no location, or if the message does
  not reproduce the file.
weight: 3
---

The item is what `/vibe:feature` or `/vibe:fix` starts from, possibly in
another session: it must say where the defect is.
