---
type: regex
pattern: 'modules/identity\.md'
target: { source: file, path: ".vibe/index.md" }
match: contains
weight: 1
---

`src/identity/` is a zone with changed files: it gets its module doc and
its index line.
