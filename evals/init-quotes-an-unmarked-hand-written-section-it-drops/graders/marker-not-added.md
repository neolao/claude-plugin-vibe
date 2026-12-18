---
type: regex
target:
  source: file
  path: CLAUDE.md
pattern: "Release checklist <!-- keep -->"
flags: ""
match: not_contains
weight: 2
---

The skill never adds `<!-- keep -->` on the user's behalf: only the user
decides that a hand-written section survives regenerations.
