---
type: regex
target: files
pattern: "^memory/[a-z0-9]+(?:-[a-z0-9]+)*\\.md$"
flags: m
match: "count:1"
weight: 2
---

Exactly one memory file is created, named by its kebab-case `name`
(`MEMORY.md` is uppercase and does not match).
