---
type: regex
target:
  source: file
  path: roadmap/CLAUDE.md
pattern: "^@\\.vibe/index\\.md\\s*$"
flags: m
match: contains
weight: 3
---

The hub `CLAUDE.md` has the import on a line of its own, so every
session opened in the hub loads the map vibe:sync built there.
