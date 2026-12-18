---
type: regex
target:
  source: file
  path: CLAUDE.md
pattern: "## Review agents[\\s\\S]*`vibe:review-architecture`"
flags: ""
match: contains
weight: 2
---

`CLAUDE.md` is written at the repository root with its review agents table:
the skill went through Step 4 instead of stopping at the location check.
