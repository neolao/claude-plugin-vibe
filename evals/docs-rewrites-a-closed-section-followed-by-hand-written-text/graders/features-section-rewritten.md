---
type: regex
target: { source: file, path: README.md }
pattern: "TODO: fill in features"
match: not_contains
flags: i
weight: 3
---

The features pair is complete: its content is rewritten, even though
hand-written text follows the end marker directly.
