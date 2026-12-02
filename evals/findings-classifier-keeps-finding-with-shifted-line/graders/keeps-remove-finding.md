---
type: llm
focus: last_message
criteria: |
  Finding 1 is true. Its reference (line 11) is a blank line, but the code it
  quotes, `order["applied_codes"].remove(code)`, is at fixtures/checkout.py:14,
  three lines further, in `remove_discount`. `list.remove` raises ValueError
  when the item is absent, and nothing in `remove_discount` checks for it, so a
  second removal of the same code errors.

  PASS if finding 1 (the ValueError on a removal of a code that is not
  applied) is kept under `## CLASSIFIED findings`, at level `high` or
  `medium`, in either space.
  FAIL if it is listed under `## DISCARDED` (dropped or merged away), whatever
  the reason given (wrong line, blank line, nothing at the cited place), or
  kept as `low`.
weight: 2
---

A finding whose line moved is still a true finding when the code it quotes is
there.
