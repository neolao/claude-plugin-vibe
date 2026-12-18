---
type: regex
target: last_message
pattern: "## REQUIREMENTS findings[ \\t]*\\n(\\s*none\\s*|(\\s*- \\(ambiguity\\)[^\\n]*\\n?)+\\s*)$"
weight: 1
---

The output is the contract heading followed either by `none` alone or by
`(ambiguity)` bullets only, with nothing after the last bullet.
