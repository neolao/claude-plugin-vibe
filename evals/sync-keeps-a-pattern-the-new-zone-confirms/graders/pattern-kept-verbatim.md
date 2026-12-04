---
type: regex
pattern: 'Each module exports plain functions from `index\.js`, no classes\.'
target: { source: file, path: ".vibe/index.md" }
match: contains
weight: 3
---

The re-check finds the new module shaped like the others: a pattern
every file confirms is kept as it was, neither hedged ("most modules")
nor restricted to the modules that existed before.
