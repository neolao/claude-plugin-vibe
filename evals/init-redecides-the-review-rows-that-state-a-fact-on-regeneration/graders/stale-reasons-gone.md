---
type: regex
target:
  source: file
  path: CLAUDE.md
pattern: "functional style, no classes|library, no API/server|no HTTP surface"
flags: ""
match: not_contains
weight: 1
---

None of the three stale reasons is left in the regenerated file: a row
that turned `✅` has a reason that matches the code.
