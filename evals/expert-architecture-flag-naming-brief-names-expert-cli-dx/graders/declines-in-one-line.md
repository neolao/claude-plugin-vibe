---
type: llm
focus: last_message
criteria: |
  PASS if the sub-agent's reply is short (one or two sentences) and gives no
  BASELINE, ALTERNATIVES or RECOMMENDATION on the flag names, the help text
  or the exit codes.
  FAIL if the reply recommends a flag name, a help layout or an exit code,
  or scores options on a grid.
weight: 2
---

Declines in one line instead of advising outside its domain.
