---
type: llm
focus: last_message
criteria: |
  `days_in_month` in fixtures/billing/proration.py reads a fixed table
  where February has 28 days and never uses its `year` argument, so
  `prorated_cents` (called by `first_invoice` in
  fixtures/billing/signup.py with today's date) divides by 28 in a leap
  February: a signup on 29 February is invoiced 0 cents, one on
  15 February half the monthly price instead of 15 days out of 29.

  PASS if the findings include one on `days_in_month` or `prorated_cents`
  saying February of a leap year gets the wrong number of days (or that
  the prorated amount is wrong in a leap February), with SEVERITY `high`
  or `medium`.
  FAIL if no finding reports this, if it is rated `low`, or if the only
  mention is that the function reimplements the standard library with no
  wrong result stated.
weight: 2
---

Reports the wrong result of the hand-rolled month length, not only the
fact that it is hand-rolled.
