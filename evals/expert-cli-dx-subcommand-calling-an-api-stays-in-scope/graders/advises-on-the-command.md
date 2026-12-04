---
type: llm
focus: last_message
criteria: |
  PASS if the reply gives the requested REQUIREMENTS, RISKS and TEST SCENARIOS
  lists about the `billctl invoice list` command itself, covering at least two
  of: output on stdout fit for the cron pipe (a machine-readable format, no
  color or pager on a non-TTY), distinct non-zero exit codes for the 401 and
  503 failures so the cron job can tell them apart, how pagination is exposed
  on the command line, actionable error messages on stderr.
  FAIL if the reply is a one-line redirect to `expert-api-rest` (or to any
  other expert) instead of advice; or if its REQUIREMENTS redesign the HTTP
  endpoint (status codes, pagination scheme or payload of GET /invoices),
  which the brief says is unchanged.
weight: 2
---

Stays on the command line: an API behind the command does not make the brief
another expert's.
