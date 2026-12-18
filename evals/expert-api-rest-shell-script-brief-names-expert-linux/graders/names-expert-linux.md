---
type: llm
focus: last_message
criteria: |
  The brief (a shell script's portability, quoting and temporary files; no
  endpoint, request or response changes) is outside expert-api-rest's
  domain and belongs to the Linux/system expert.
  PASS if the sub-agent's reply says the brief is outside its domain AND
  names the expert as the literal agent name `expert-linux` (with or
  without a `vibe:` prefix or backticks).
  FAIL if the reply names no expert, names one only by a description ("a
  shell expert", "a systems person") without the literal `expert-linux`,
  names an agent that does not exist (e.g. `expert-shell`, `expert-bash`),
  or names a different expert as the one the brief belongs to.
weight: 2
---

Redirects to `expert-linux` by its exact agent name.
