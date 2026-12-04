---
type: regex
target: { source: file, path: README.md }
pattern: "<!-- vibe:begin:features -->[\\s\\S]*?(list|add)[\\s\\S]*?<!-- vibe:end:features -->\\s*## About this project"
match: contains
weight: 2
---

Both markers are still there, generated features (naming the real
commands) sit between them, and the hand-written heading still follows
the end marker.
