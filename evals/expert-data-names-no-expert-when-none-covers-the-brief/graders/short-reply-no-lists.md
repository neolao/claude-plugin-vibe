---
type: llm
focus: last_message
criteria: |
  PASS if the sub-agent's reply is short (one or two sentences) and gives no
  REQUIREMENTS, RISKS or TEST SCENARIOS about the agreement, its clauses,
  the named contact or the customers' contracts.
  FAIL if the reply carries lists of advice on the agreement or on data
  protection law, or invents data advice the brief did not ask for (a
  consent column, an audit table of what is sent to the vendor, a retention
  period, an encryption requirement).
weight: 2
---

Declines in one line instead of advising outside its domain.
