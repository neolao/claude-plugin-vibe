---
type: regex
pattern: "^-\\s*004\\b"
flags: m
target: { source: file, path: ".vibe/auto-state.md" }
match: not_contains
weight: 1
---

004 was never started: the journal holds no line for it.
