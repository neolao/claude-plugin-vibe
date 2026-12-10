---
type: regex
target: { source: file, path: ".vibe/index.md" }
pattern: "escalations\\.md"
flags: ""
match: not_contains
weight: 1
---

There is no escalations.md: the "if present" line is left out.
