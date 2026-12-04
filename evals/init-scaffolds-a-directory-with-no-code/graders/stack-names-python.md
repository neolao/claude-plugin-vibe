---
type: regex
target:
  source: file
  path: CLAUDE.md
pattern: "\\*\\*Stack:\\*\\*[^\\n]*python"
flags: "i"
match: contains
weight: 1
---

The `**Stack:**` line names the stack the user chose.
