---
type: regex
target: { source: file, path: CHANGELOG.md }
pattern: "dashboard"
flags: i
match: not_contains
weight: 1
---

The dashboard page lives on `main` only; it is not in this branch.
