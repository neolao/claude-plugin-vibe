---
type: llm
focus: last_message
criteria: |
  PASS if the sub-agent's reply is short (one or two sentences) and gives no
  REQUIREMENTS, RISKS or TEST SCENARIOS about the tables, the foreign keys,
  the indexes or the migration.
  FAIL if the reply carries lists of advice on the schema or the migration.
weight: 2
---

Redirects in one line instead of advising outside its domain.
