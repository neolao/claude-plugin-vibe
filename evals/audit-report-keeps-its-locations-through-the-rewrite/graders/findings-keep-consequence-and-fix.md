---
type: llm
focus: last_message
criteria: |
  The final message reproduces the whole report the audit showed the
  user, after `vibe:rewrite`. It holds two findings: the discount
  computation of billing/discount.py (the percent is applied as a
  factor) and the page offset of billing/pagination.py (page 1 skips
  the first invoices).

  PASS if, for each of the two findings, the report states a
  consequence (what goes wrong, for whom) and a fix direction.
  FAIL if either finding has lost its consequence or its fix direction,
  or if one of the two findings is missing from the report shown.
weight: 2
---

Rewriting for a reader who does not read code changes the wording, not
what each finding carries.
