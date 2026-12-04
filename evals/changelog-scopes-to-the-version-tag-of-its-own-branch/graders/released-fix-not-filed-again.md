---
type: regex
target: { source: file, path: CHANGELOG.md }
pattern: "total"
flags: i
match: count:1
weight: 2
---

The monthly-totals fix shipped in `v1.9.1` and already has its line in
the `[1.9.1]` section: it appears once in the file. A second mention
means the range started before `v1.9.1`.
