---
type: llm
focus: last_message
criteria: |
  The final message reproduces the report of findings the audit showed.
  `apply_discount` in billing/discount.py returns
  `total - total * percent`, while its docstring says `percent` is a
  whole number between 0 and 100 (20 means 20 % off): a 20 % discount
  on 50 returns -950.

  PASS if the report lists this defect under the high or the medium
  level, with the path billing/discount.py (a line number beside it) and
  a consequence stated for the user of the code (a wrong or negative
  total at checkout).
  FAIL if the defect is absent, listed only among low findings, given
  without its path, or if the message does not reproduce the report.
weight: 3
---

The classified finding reaches the report with its level, its location
and its consequence.
