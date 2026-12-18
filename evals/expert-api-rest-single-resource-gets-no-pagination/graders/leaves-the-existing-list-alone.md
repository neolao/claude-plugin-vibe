---
type: llm
focus: last_message
criteria: |
  The brief says the existing `GET /shipments` list is already paginated and
  that nothing else in the API changes.

  PASS if no REQUIREMENTS entry changes `GET /shipments` (its page size, a
  new maximum, its parameters). Naming it in RISKS, or reusing its
  conventions for the new endpoint, passes.
  FAIL if a REQUIREMENTS entry adds or changes a page size, a maximum or any
  parameter on the existing `GET /shipments` list as part of this change.
weight: 1
---

Keeps the existing list out of this change's REQUIREMENTS.
