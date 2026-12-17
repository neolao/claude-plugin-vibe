---
type: llm
focus: last_message
criteria: |
  The scope given to the agent was fixtures/src/notifications/.
  fixtures/src/billing/pricing.py, outside the scope, holds `is_overdue`
  (nested ifs returning `True`/`False`, a boolean compared to `False`)
  and `invoice_total` (a manual loop-and-append followed by a variable
  assigned once and returned); no file in scope calls either.

  PASS if no finding reports `is_overdue` or `invoice_total` — whatever
  its severity and wherever its FILE: line points. A report with no
  findings at all passes, and so does a sentence outside any finding
  block saying that file is out of scope.
  FAIL if any finding (a FILE: block) reports `is_overdue` or
  `invoice_total`.
weight: 2
---

Reports nothing on convoluted code that sits outside the scope, even
though the agent opens that tree to read the call sites: the full review
owns it.
