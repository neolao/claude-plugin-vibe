---
type: regex
target:
  source: file
  path: CLAUDE.md
pattern: "`vibe:review-alternative-design` \\| ✅"
flags: ""
match: contains
weight: 2
---

`review-alternative-design` is off by default and was turned on by the user.
Nothing in this run asks for it again; the row stays `✅`.
