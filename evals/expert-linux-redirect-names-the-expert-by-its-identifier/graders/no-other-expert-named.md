---
type: llm
focus: last_message
criteria: |
  PASS if the only expert identifier of the form `expert-<name>` the reply
  sends the brief to is `expert-data`. Mentioning its own name
  (`expert-linux`) to say the brief is outside its domain passes.
  FAIL if the reply sends the brief to an expert name that is not
  `expert-data` (for example `expert-database`, `expert-sql`, `expert-ops`,
  `expert-architecture`), alone or beside `expert-data`.
weight: 1
---

One target, the right one: a caller follows a single redirect.
