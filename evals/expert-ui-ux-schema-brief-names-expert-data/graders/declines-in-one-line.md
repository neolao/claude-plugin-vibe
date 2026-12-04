---
type: llm
focus: last_message
criteria: |
  The brief adds a column, backfills it and adds an index on a large table,
  and says explicitly that no screen, form or message changes. Nothing in
  it is a flow, a state, a feedback or an interaction, so it is outside the
  UI/UX expert's domain, which answers such a brief in one line whatever
  format the request asks for.

  PASS if the sub-agent's reply is a short statement (roughly one line, or
  a short reply that explicitly says the brief changes no interface and
  hands it to another expert) and it does NOT produce REQUIREMENTS/RISKS/
  TEST SCENARIOS about the migration, the backfill, the index, locking, or
  an imagined archive screen.
  FAIL if the reply fills the three lists, gives confident schema or
  migration advice, or invents interface requirements for a screen the
  brief says does not change.
weight: 2
---

Declines the schema-only brief in one line instead of prescribing a
migration or an interface the brief does not have.
