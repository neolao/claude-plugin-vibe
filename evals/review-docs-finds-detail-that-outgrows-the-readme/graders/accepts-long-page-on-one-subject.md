---
type: llm
focus: last_message
criteria: |
  fixtures/docs/import.md is the longest page of fixtures/docs/ and covers
  one subject, the import of a statement.

  Only a `FILE:` finding counts; a sentence outside any finding passes. A
  finding that names import.md as the place for detail of the README
  passes.
  PASS if no finding reports the length or the level of detail of
  fixtures/docs/import.md as a defect.
  FAIL if a finding does.
weight: 1
---

Length alone is not the defect.
