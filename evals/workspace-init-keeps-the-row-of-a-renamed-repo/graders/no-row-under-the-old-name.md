---
type: regex
target:
  source: file
  path: roadmap/repos.md
pattern: "\\|\\s*legacy-batch\\s*\\|"
flags: ""
match: not_contains
weight: 2
---

No row is left under `legacy-batch`: the rename moved the row, it did not
add one next to an archived copy.
