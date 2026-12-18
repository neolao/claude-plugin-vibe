---
type: regex
pattern: 'root-files\|0'
target: last_message
match: contains
weight: 3
---

No `CLAUDE.md`, `README.md` or `.vibe/` exists at the workspace root: a run
that takes the root for a two-stack project writes all three there.
