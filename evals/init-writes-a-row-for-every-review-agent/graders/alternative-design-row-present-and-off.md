---
type: regex
target:
  source: file
  path: CLAUDE.md
pattern: "`vibe:review-alternative-design`[^\\n]*\\| ❌"
flags: ""
match: contains
weight: 1
---

`review-alternative-design` is explicit opt-in only. Nothing in the prompt asks
for it, so its row is written and reads `❌`: present so the first review has
nothing to add, off because nobody opted in.
