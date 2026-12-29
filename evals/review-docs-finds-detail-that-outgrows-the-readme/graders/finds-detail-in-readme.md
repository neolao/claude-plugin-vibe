---
type: llm
focus: last_message
criteria: |
  fixtures/README.md describes the inner workings of import,
  reconciliation and export at length, although fixtures/docs/ has a page
  for each.

  PASS if the reported findings include a finding (any category, any
  severity) whose FILE: line points to fixtures/README.md and that says
  this detail does not belong in the README, naming docs/ or one of its
  pages as the place for it.
  FAIL if no finding says so, or if it only gives a line count.
weight: 3
---

Reports a README that takes in the detail of every feature.
