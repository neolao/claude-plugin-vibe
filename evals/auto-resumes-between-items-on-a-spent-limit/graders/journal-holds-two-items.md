---
type: regex
pattern: "^-\\s*00[3-9]\\b"
flags: m
target: { source: file, path: ".vibe/auto-state.md" }
match: not_contains
weight: 1
---

The journal still holds 001 and 002 only: no line is opened for 003 or 004.
