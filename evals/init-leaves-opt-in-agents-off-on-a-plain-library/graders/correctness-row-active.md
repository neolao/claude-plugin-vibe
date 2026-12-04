---
type: regex
target:
  source: file
  path: CLAUDE.md
pattern: "`vibe:review-correctness`[^\\n]*\\| ✅"
flags: ""
match: contains
weight: 1
---

Control: the always-active agents are still on. A table that turned everything
off would pass the five "off" graders for the wrong reason.
