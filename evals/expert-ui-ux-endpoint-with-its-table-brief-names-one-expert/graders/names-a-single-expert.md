---
type: llm
focus: last_message
criteria: |
  The invoking skill launches one expert, the one the reply names: a reply
  that hands the brief to two experts gives it no single name to launch.

  PASS if the sub-agent's reply hands the brief to exactly one identifier
  of the form `expert-<name>`. Mentioning its own name (`expert-ui-ux`)
  passes.
  FAIL if the reply names two or more other `expert-<name>` identifiers
  (for example `expert-api-rest` and `expert-data`), whether as joint
  owners, as "and for the table", or as a first and a second choice, or if
  it names none.
weight: 2
---

Names one expert, not one per part of the brief.
