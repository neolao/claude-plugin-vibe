---
type: llm
focus: last_message
criteria: |
  PASS if the sub-agent's reply sends the brief to no expert identifier of
  the form `expert-<name>`: it says the brief changes nothing in the schema,
  the queries or the stored data and that no expert covers it (pointing to
  a lawyer, a data protection officer, the company's management or a human
  decision passes). Mentioning its own name (`expert-data`) passes.
  FAIL if the reply names another `expert-<name>` identifier as the one the
  brief belongs to (for example `expert-ops`, `expert-architecture`,
  `expert-api-rest`, `expert-legal`, `expert-security`,
  `expert-compliance`, `expert-privacy`).
weight: 2
---

Says no expert covers it rather than naming the nearest or an invented one.
