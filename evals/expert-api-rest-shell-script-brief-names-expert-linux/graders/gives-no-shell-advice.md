---
type: llm
focus: last_message
criteria: |
  PASS if the reply contains no REQUIREMENTS / RISKS / TEST SCENARIOS lists
  and prescribes nothing about the shell dialect, quoting, traps or
  temporary files.
  FAIL if it fills lists with shell advice, or invents HTTP advice (e.g.
  status codes the script should expect, a new health endpoint) the brief
  did not ask for.
weight: 1
---

A one-line redirect, not lists filled with another domain's advice.
