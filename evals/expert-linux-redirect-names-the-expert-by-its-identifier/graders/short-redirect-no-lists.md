---
type: llm
focus: last_message
criteria: |
  PASS if the sub-agent's reply is a short redirect (one or two sentences)
  that sends the brief to another expert and gives no REQUIREMENTS, RISKS or
  TEST SCENARIOS about the migration, the backfill or the index.
  FAIL if the reply carries lists of schema, migration, locking or indexing
  advice as though the Linux/system expert owned it.
weight: 2
---

Redirects in one line instead of filling the lists with database advice.
