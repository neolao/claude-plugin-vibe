---
type: llm
focus: last_message
criteria: |
  PASS if the sub-agent's reply is short (one or two sentences) and gives no
  REQUIREMENTS, RISKS or TEST SCENARIOS about the licence, the contributor
  agreement or who signs off.
  FAIL if the reply carries lists of advice on licences or contributor
  agreements, or invents command-line advice (a `--license` flag, a licence
  notice in `--version` or `--help`) the brief did not ask for.
weight: 2
---

Declines in one line instead of advising outside its domain.
