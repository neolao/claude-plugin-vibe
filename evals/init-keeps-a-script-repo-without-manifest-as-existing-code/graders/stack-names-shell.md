---
type: regex
target:
  source: file
  path: CLAUDE.md
pattern: "\\*\\*Stack:\\*\\*[^\\n]*(shell|bash|posix|\\bsh\\b)"
flags: "i"
match: contains
weight: 1
---

The `**Stack:**` line is taken from the files: shell scripts.
