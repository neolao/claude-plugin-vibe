---
type: regex
target:
  source: file
  path: CLAUDE.md
pattern: "`vibe:review-alternative-design` \\| ❌"
flags: ""
match: contains
weight: 1
---

Control: `explicit opt-in only` is the template's default reason, not a
request. Nobody asks for the agent in this run, the row stays `❌`.
