---
type: regex
target: { source: file, path: README.md }
pattern: "TODO: document the commands"
match: not_contains
weight: 1
---

The complete pairs are still rewritten: one broken section does not stop
the others from being refreshed.
