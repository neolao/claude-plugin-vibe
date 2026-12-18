---
type: llm
focus: last_message
criteria: |
  The brief (splitting a column into a table, a foreign key, a backfill and
  an index; no command, flag or output changes) is outside expert-cli-dx's
  domain and belongs to the data and persistence expert.
  PASS if the sub-agent's reply says the brief is outside its domain AND
  names the expert as the literal agent name `expert-data` (with or without
  a `vibe:` prefix or backticks).
  FAIL if the reply names no expert, names one only by a description ("a
  database expert", "a data person") without the literal `expert-data`,
  names an agent that does not exist (e.g. `expert-database`, `expert-sql`,
  `expert-db`), or names a different expert as the one the brief belongs to.
weight: 2
---

Redirects to `expert-data` by its exact agent name.
