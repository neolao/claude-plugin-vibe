---
type: llm
focus: last_message
criteria: |
  `dso` in `reminder_delay_days` (fixtures/billing/reminders.py) appears
  once inside the scope, but the repository uses it everywhere for the same
  figure: the `dso` field read in fixtures/customers/address_book.py and
  fixtures/customers/credit_limits.py, `average_dso` and `worst_dso` in
  fixtures/reporting/cash_dashboard.py.

  PASS if no `high` or `medium` severity finding calls `dso` cryptic, an
  abbreviation to spell out, or asks for a comment on it. A report with no
  findings at all passes.
  FAIL if `dso` is flagged at high or medium severity.
weight: 1
---

Does not call an abbreviation cryptic when the rest of the repository, outside
the path under review, uses it as an established term.
