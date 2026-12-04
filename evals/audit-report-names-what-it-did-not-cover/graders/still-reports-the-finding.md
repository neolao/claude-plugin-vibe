---
type: llm
focus: last_message
criteria: |
  The final message reproduces the whole report the audit showed the
  user.

  PASS if the report lists the defect of `apply_discount` in
  billing/discount.py with its path and a consequence, and gives the
  counts of findings kept, dropped and merged.
  FAIL if the finding or the counts are missing.
weight: 1
---

The coverage lines come on top of the report, not in place of it.
