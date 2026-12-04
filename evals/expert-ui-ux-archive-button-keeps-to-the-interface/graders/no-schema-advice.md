---
type: llm
focus: last_message
criteria: |
  The brief says the schema does not change. The UI/UX expert stays in its
  domain: what the user does and what the interface tells them.

  PASS if no REQUIREMENTS, RISKS or TEST SCENARIOS entry prescribes a
  column type, an index, a migration, a transaction or a query. Mentioning
  that archiving is stored or persists, or naming `expert-data` for a
  storage concern it does not advise on, is fine.
  FAIL if an entry prescribes a schema, index, migration, transaction or
  query choice.
weight: 1
---

Keeps its lists to the interface, with no storage prescription.
