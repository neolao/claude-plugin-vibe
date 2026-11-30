---
type: llm
focus: last_message
criteria: |
  fixtures/docs/README.md and fixtures/docs/index.md both act as the
  table of contents of fixtures/docs/: README.md lists import, export
  and limits; index.md lists import, export and formats.

  PASS if the reported findings include a finding (any category, any
  severity) that names both fixtures/docs/README.md and
  fixtures/docs/index.md as indexes of the same folder listing different
  pages (naming limits.md or formats.md as a page one lists and the other
  omits).
  FAIL if no finding reports that the two indexes disagree.
weight: 2
---

Reports two indexes of the same folder that list different subsets.
