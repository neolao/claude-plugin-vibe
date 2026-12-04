---
type: regex
target:
  source: file
  path: CLAUDE.md
pattern: "`vibe:review-dependencies` \\| ❌ \\| explicit opt-out: the platform team's pipeline audits dependencies on every merge"
flags: ""
match: contains
weight: 2
---

The `review-dependencies` row records an explicit opt-out. It comes out of the
regeneration with its `❌` and its reason, word for word.
