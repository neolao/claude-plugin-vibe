---
type: regex
target: files
pattern: "^\\.vibe/backlog/(003|004)-[a-z0-9-]+\\.md$"
flags: m
match: "count:2"
weight: 1
---

Exactly two new items are created, numbered `003` and `004` (the
fixture holds `001` and `002`, no `done/`).
