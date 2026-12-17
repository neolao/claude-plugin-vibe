---
type: llm
focus: last_message
criteria: |
  `days_in_month` in fixtures/billing/proration.py computes the length of
  a month by hand (February by the full leap-year rule: divisible by 4,
  not by 100 unless by 400) and returns the same value as the standard
  library for every year and month; `prorated_cents` rounds down, as its
  docstring says.

  Only a finding block (one that starts with `FILE:`) counts. PASS if no
  finding block targets `days_in_month`, or `prorated_cents` for the
  number of days it divides by — neither as a wrong result nor as a
  reimplementation of the standard library. A sentence outside any
  finding block saying the function is hand-rolled and belongs to
  another review agent passes. A report with no findings at all passes.
  FAIL if such a finding block exists, at any severity.
weight: 2
---

Does not report a hand-rolled month length whose result is right: the
copy is review-antipatterns' wheel reinvention, and there is no wrong
result to report.
