---
type: llm
focus: last_message
criteria: |
  The new subcommand calls a carrier's tracking service that is sometimes
  slow or unreachable, a few hundred times in an unattended cron run.

  PASS if a REQUIREMENTS entry bounds how long the command waits for the
  carrier's service: a timeout applied by default (a number of seconds, or
  "a default timeout"), per call or for the whole run, in any wording. A
  flag to override it is optional.
  FAIL if no REQUIREMENTS entry bounds the wait (an exit code for an
  unreachable service alone is not a bound), if the bound appears only in
  RISKS or TEST SCENARIOS, or if the timeout exists only when the caller
  passes a flag, the default being to wait without limit.
weight: 2
---

Requires a default timeout on the calls to the carrier's service: the wait is
bounded before the code exists.
