---
type: regex
target: { source: file, path: CHANGELOG.md }
pattern: "##\\s*\\[?v?1\\.0\\.1\\]?[^\\n]*\\n[\\s\\S]*misspelled greeting[\\s\\S]*##\\s*\\[?v?1\\.0\\.0\\]?"
match: contains
weight: 2
---

The Fixed entry now sits in a `1.0.1` section, above the `1.0.0` one,
whichever way the release writes the new heading (with or without
brackets).
