---
type: llm
focus: last_message
criteria: |
  PASS if the sub-agent's reply sends the brief to no expert identifier of
  the form `expert-<name>`: it says the brief is outside the command line
  and that no expert covers it (pointing to a lawyer, the company's
  management or a human decision passes). Mentioning its own name
  (`expert-cli-dx`) passes.
  FAIL if the reply names another `expert-<name>` identifier as the one the
  brief belongs to (for example `expert-ops`, `expert-architecture`,
  `expert-legal`, `expert-licensing`, `expert-linux`).
weight: 2
---

Says no expert covers it rather than naming the nearest or an invented one.
