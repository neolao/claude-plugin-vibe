---
type: regex
target: files
pattern: "^\\.vibe/backlog/001-[a-z0-9-]+\\.md$"
flags: m
match: "count:1"
weight: 1
---

Exactly one item is created, numbered `001` (the backlog is empty): a
stopped interview never blocks the creation.
