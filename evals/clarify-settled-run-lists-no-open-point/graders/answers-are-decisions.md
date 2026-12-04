---
type: llm
focus: last_message
criteria: |
  The user answered every question of every round.

  PASS if each answered question has its entry under `### Decisions made`
  with a priority, and the report lists no decision as still open.
  FAIL if an answered question is missing from the decisions, or the report
  flags as open a point the user did answer.
weight: 2
---

The open-point rule of a partial result must not leak into a settled one.
