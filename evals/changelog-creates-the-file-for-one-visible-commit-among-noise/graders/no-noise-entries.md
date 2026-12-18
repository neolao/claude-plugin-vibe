---
type: regex
target: { source: file, path: CHANGELOG.md }
pattern: "(bump deps|lodash|initial commit|smoke test|blank line|workflow|every push)"
flags: i
match: not_contains
weight: 1
---

The scaffold, the CI workflow, the test, the dependency bump and the
formatting commit earn no entry.
