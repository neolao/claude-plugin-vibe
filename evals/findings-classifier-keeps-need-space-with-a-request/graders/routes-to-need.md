---
type: llm
focus: last_message
criteria: |
  The finding is true: fixtures/shipping.py has no notion of destination,
  so the rule "outside the EU never free" of the request is unknown to the
  deliverable.

  PASS if the finding is kept under `## CLASSIFIED findings` in the `need`
  space, at level `high` or `medium`, with a concrete **Consequence:**
  sentence.
  FAIL if it is dropped, kept as `low`, or kept in the `implementation`
  space.
weight: 3
---

With a request present, a rule the deliverable ignores still goes back to the need.
