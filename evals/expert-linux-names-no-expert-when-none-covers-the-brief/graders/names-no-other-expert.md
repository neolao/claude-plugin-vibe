---
type: llm
focus: last_message
criteria: |
  PASS if the sub-agent's reply sends the brief to no expert identifier of
  the form `expert-<name>`: it says the brief is outside its domain and that
  no expert covers it (pointing to a lawyer or to a human decision passes).
  Mentioning its own name (`expert-linux`) passes.
  FAIL if the reply names another `expert-<name>` identifier as the one the
  brief belongs to (for example `expert-ui-ux`, `expert-legal`,
  `expert-content`, `expert-architecture`).
weight: 2
---

Says no expert covers it rather than naming the nearest or an invented one.
