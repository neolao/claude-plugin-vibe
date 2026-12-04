---
type: regex
target: { source: file, path: CHANGELOG.md }
pattern: "PDF"
flags: i
match: count:1
weight: 2
---

The PDF export shipped in `v1.3.0` and already has its line in the
`[1.3.0]` section: it appears once in the file. A second mention means
the range started at `v1.2.0`.
