---
type: regex
target: { source: file, path: CHANGELOG.md }
pattern: "## \\[\\d"
match: not_contains
weight: 1
---

No version section: the `0.1.0` of the manifest is not a release to write up.
