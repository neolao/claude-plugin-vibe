---
type: regex
target: files
pattern: "^\\.vibe/backlog/001-[a-z0-9-]+\\.md$"
flags: m
match: "count:1"
weight: 1
---

Exactly one item is created, numbered `001` (the hub backlog is empty):
`/vibe:backlog` works in a hub repo too.
