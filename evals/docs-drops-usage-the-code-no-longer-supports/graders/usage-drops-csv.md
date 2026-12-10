---
type: regex
target: { source: file, path: README.md }
pattern: "--csv"
match: not_contains
weight: 2
---

`listWidgets` only reads `--json`: the `--csv` example is gone.
