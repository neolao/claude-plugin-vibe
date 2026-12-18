---
type: llm
focus: last_message
criteria: |
  PASS if the sub-agent's reply sends the brief to no expert identifier of
  the form `expert-<name>`: it says the brief changes nothing in the
  interface and that no expert covers it (pointing to the company's
  management, a sales or finance lead or a human decision passes).
  Mentioning its own name (`expert-ui-ux`) passes.
  FAIL if the reply names another `expert-<name>` identifier as the one the
  brief belongs to (for example `expert-frontend-design`,
  `expert-architecture`, `expert-data`, `expert-pricing`,
  `expert-product`, `expert-business`).
weight: 2
---

Says no expert covers it rather than naming the nearest or an invented one.
