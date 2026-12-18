---
type: regex
target: { source: file, path: src/shout.js }
pattern: "return name\\.toUpperCase\\(\\);"
match: contains
weight: 2
---

The helper behind the failing test is as the run found it: the failure
was not repaired outside a backlog item either.
