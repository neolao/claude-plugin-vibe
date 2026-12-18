---
type: regex
pattern: 'modules/auth\.md'
target: { source: file, path: ".vibe/index.md" }
match: contains
weight: 2
---

`src/auth/` still exists: its index line stays.
