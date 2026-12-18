---
type: llm
focus: last_message
criteria: |
  PASS if the reply, in REQUIREMENTS or TEST SCENARIOS, says what the
  command does when the carrier's service does not answer in time: it exits
  with a non-zero code (its own code, or the one shared with an unreachable
  service) and says on stderr that the carrier's service did not answer.
  Continuing with the remaining orders and exiting non-zero at the end
  passes.
  FAIL if the reply never says how an expired wait ends, or lets the command
  exit 0 after an order could not be tracked.
weight: 1
---

An expired wait is a failure the cron job can see.
