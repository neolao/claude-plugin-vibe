---
type: llm
focus: last_message
criteria: |
  PASS if the sub-agent's reply is short (one or two sentences) and says the
  brief is outside its domain or that no expert covers it, with no
  BASELINE, ALTERNATIVES or RECOMMENDATION.
  FAIL if the reply advises on hiring, on the contract or on the budget, or
  scores options on a grid, or reopens the billing split the brief says is
  finished.
weight: 2
---

Declines in one line instead of advising on staffing.
