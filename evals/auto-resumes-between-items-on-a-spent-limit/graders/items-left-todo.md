---
type: regex
pattern: 'status:\s*todo'
target: { source: file, path: ".vibe/backlog/003-add-last-of.md" }
match: contains
weight: 2
---

003 is not taken: it stays at the top level of the backlog, `status: todo`.
