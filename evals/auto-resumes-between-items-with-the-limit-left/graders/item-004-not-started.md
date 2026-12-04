---
type: regex
pattern: 'status:\s*todo'
target: { source: file, path: ".vibe/backlog/004-add-average-helper.md" }
match: contains
weight: 2
---

With 003 the run holds its three items: 004 stays at the top level of the
backlog, `status: todo`, although it is eligible.
