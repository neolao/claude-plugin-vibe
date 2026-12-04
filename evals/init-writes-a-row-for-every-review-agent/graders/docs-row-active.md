---
type: regex
target:
  source: file
  path: CLAUDE.md
pattern: "`vibe:review-docs`[^\\n]*\\| ✅"
flags: ""
match: contains
weight: 1
---

`review-docs` is active when Markdown documentation beyond the README exists,
and `.vibe/` exists once `vibe:init` has run `vibe:sync`: its row is `✅`.
