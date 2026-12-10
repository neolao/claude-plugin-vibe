---
type: regex
target: { source: file, path: ".vibe/index.md" }
pattern: "\\]\\((\\./)?decisions/?\\)"
flags: ""
match: contains
weight: 2
---

decisions/ exists: Other context files links to it.
