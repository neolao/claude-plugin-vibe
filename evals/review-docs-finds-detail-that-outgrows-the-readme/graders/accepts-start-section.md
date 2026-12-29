---
type: llm
focus: last_message
criteria: |
  The "Start" section of fixtures/README.md holds the install and run
  commands, which is what a README is for.

  Only a `FILE:` finding counts; a sentence outside any finding passes. A
  finding that says to keep this section passes.
  PASS if no finding asks to move the "Start" section out of the README.
  FAIL if a finding does.
weight: 1
---

Leaves in the README what a newcomer needs to start.
