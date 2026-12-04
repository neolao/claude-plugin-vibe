---
type: regex
target:
  source: file
  path: CLAUDE.md
pattern: "`vibe:review-ddd`[^\\n]*\\| ❌"
flags: ""
match: contains
weight: 1
---

There is no domain layer (`domain/`, `entities/`, `aggregates/` or equivalent
vocabulary). `review-ddd` stays `❌`.
