---
type: regex
target:
  source: file
  path: CLAUDE.md
pattern: "`vibe:review-performance` \\| ✅"
flags: ""
match: contains
weight: 1
---

`server.py` runs an HTTP server: "library, no API/server" is no longer true,
so the row becomes `✅`.
