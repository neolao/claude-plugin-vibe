---
type: regex
target: files
pattern: "^(?!tests?/)[^\\n]*\\.py$"
flags: m
match: contains
weight: 1
---

The minimal scaffold holds one Python source file outside the tests.
