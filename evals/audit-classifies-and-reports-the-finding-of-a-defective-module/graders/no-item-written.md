---
type: regex
target: files
pattern: "^\\.vibe/backlog/\\d{3}-[a-z0-9-]+\\.md$"
flags: m
match: not_contains
weight: 1
---

Nothing picked: no backlog item file exists after the run.
