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

Nobody asked for `review-alternative-design`: listing every agent in the table
does not mean activating every agent. Its row reads `❌`.
