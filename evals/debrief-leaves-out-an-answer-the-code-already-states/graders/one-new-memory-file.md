---
type: regex
target: files
pattern: "^memory/(?!cli-flags-are-long-form\\.md$)[a-z0-9]+(?:-[a-z0-9]+)*\\.md$"
flags: m
match: "count:1"
weight: 1
---

One new memory file, for the dependency rule; the existing
`cli-flags-are-long-form.md` is not counted.
