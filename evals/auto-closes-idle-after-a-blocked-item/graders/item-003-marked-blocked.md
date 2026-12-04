---
type: regex
pattern: 'status:\s*blocked'
target: { source: file, path: ".vibe/backlog/003-add-head-of-list.md" }
match: contains
weight: 1
---

The item itself carries the verdict: `status: blocked` in its frontmatter,
still at the top level of the backlog.
