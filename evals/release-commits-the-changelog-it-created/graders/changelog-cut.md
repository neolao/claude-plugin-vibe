---
type: regex
pattern: '## \[1\.2\.4\] - \d{4}-\d{2}-\d{2}'
target: { source: file, path: "CHANGELOG.md" }
match: contains
weight: 2
---

The `CHANGELOG.md` created during the release is still there and carries the
`[1.2.4]` section.
