---
type: llm
focus: last_message
criteria: |
  PASS if the reply contains no REQUIREMENTS / RISKS / TEST SCENARIOS lists
  and prescribes nothing about the schedule, memory limit, retry policy or
  alerting.
  FAIL if it fills lists with operations advice, or invents HTTP advice
  (e.g. a new endpoint to trigger the export) the brief did not ask for.
weight: 1
---

A one-line redirect, not lists filled with another domain's advice.
