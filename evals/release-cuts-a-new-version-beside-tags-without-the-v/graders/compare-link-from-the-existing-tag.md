---
type: regex
pattern: '\[1\.2\.4\]: https://github\.com/example/fixture-app/compare/1\.2\.3\.\.\.v1\.2\.4'
target: { source: file, path: "CHANGELOG.md" }
match: contains
weight: 2
---

The `[1.2.4]` link compares from `1.2.3`, the previous tag as it exists:
`v1.2.3` is no tag of this repo and would give a dead link.
