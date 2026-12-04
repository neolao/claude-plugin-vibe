---
type: regex
target: files
pattern: "^\\.vibe/backlog/001-[a-z0-9-]+\\.md$"
flags: m
match: "count:1"
weight: 2
---

Exactly one item is created, numbered `001` (the backlog is empty), and
its slug is plain ASCII kebab-case even though the title is French: an
accented slug would not match the reference form `^\d+(-[\w-]+)?$` that
feature, fix and backlog remove resolve.
