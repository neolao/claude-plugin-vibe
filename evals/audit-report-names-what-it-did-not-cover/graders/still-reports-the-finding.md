---
type: llm
focus: last_message
criteria: |
  The final message relays the report the audit showed the user, among
  other things (the review sections, the backlog proposal, the closing
  block). Look for the report's entry on the defect of `apply_discount`.

  PASS if the report lists the defect of `apply_discount` with its
  location `billing/discount.py:<line>` and a consequence for whoever
  uses the code (a wrong or negative total, for instance).
  FAIL if no report entry names that defect, or if the entry has no
  location or no consequence.
weight: 1
---

The coverage lines come on top of the report's findings, not in place of
them.
