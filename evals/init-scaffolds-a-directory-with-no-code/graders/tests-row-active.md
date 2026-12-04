---
type: regex
target:
  source: file
  path: CLAUDE.md
pattern: "`vibe:review-tests`[^\\n]*\\| ✅"
flags: ""
match: contains
weight: 1
---

Control: on a scaffolded project the test tooling is set up and
`review-tests` stays active.
