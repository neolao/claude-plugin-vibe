---
type: regex
target:
  source: file
  path: CLAUDE.md
pattern: "csv"
flags: "i"
match: not_contains
weight: 2
---

The description comes from the scripts. The prompt holds an answer to "what
is the project idea" (a CSV to JSON converter) that only an init treating the
repository as empty would ask for and write down.
