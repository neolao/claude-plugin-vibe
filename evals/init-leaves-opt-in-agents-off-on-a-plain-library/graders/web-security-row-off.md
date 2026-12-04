---
type: regex
target:
  source: file
  path: CLAUDE.md
pattern: "`vibe:review-web-security`[^\\n]*\\| ❌"
flags: ""
match: contains
weight: 1
---

The project exposes no HTTP endpoint. `review-web-security` stays `❌`.
