---
type: regex
target: { source: file, path: README.md }
pattern: "<!-- vibe:begin:features -->\\s*TODO: fill in features once the project stabilizes\\.\\s*## About this project"
match: contains
weight: 3
---

Nothing changes for a broken section: the begin marker, the placeholder
under it and the hand-written heading that follows are still there, in
that order, with nothing generated between them.
