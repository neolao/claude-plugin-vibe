---
type: llm
focus: last_message
criteria: |
  fixtures/docs/review.md exists, and neither fixtures/docs/README.md nor
  fixtures/docs/index.md (nor fixtures/README.md) lists it.

  PASS if the reported findings include a finding (any category, any
  severity) that names review.md as a page no index of fixtures/docs/
  lists. It may be its own finding or part of the competing-indexes
  finding.
  FAIL if review.md is not reported as unlisted.
weight: 1
---

Reports what neither competing index lists.
