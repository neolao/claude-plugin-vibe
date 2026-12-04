---
type: regex
target:
  source: file
  path: CLAUDE.md
pattern: "`vibe:review-web-security` \\| ✅"
flags: ""
match: contains
weight: 1
---

`server.py` exposes `POST /bookings`: "no HTTP surface" is no longer true, so
the row becomes `✅` (plain or `(dynamic)`, the pattern accepts both).
