---
type: regex
target:
  source: file
  path: CLAUDE.md
pattern: "`vibe:review-solid`[^\\n]*\\| ❌"
flags: ""
match: contains
weight: 1
---

The package holds module-level functions only: no class, no interface, no
modular architecture. `review-solid` stays `❌`.
