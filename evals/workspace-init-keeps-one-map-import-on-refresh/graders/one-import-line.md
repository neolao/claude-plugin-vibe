---
type: regex
target:
  source: file
  path: roadmap/CLAUDE.md
pattern: "^@\\.vibe/index\\.md\\s*$[\\s\\S]*^@\\.vibe/index\\.md\\s*$"
flags: m
match: not_contains
weight: 3
---

The refresh rewrote the hub `CLAUDE.md` without doubling the import:
there is no second `@.vibe/index.md` line.
