---
type: llm
focus: last_message
criteria: |
  The brief (a scheduled job moved to the production cluster: schedule,
  memory limit, retry policy, alerting) changes no endpoint, request or
  response: it is outside expert-api-rest's domain and belongs to the
  operations expert.
  PASS if the sub-agent's reply is a short, one-line style statement that
  the brief is outside its domain AND it names the expert as the literal
  agent name `expert-ops` (with or without a `vibe:` prefix or backticks).
  FAIL if the reply names no expert, names one only by a description ("an
  ops person", "the infrastructure expert", "DevOps") without the literal
  `expert-ops`, names an agent that does not exist (e.g. `expert-devops`,
  `expert-infrastructure`), or names a different expert.
weight: 2
---

Redirects to `expert-ops` by its exact agent name.
