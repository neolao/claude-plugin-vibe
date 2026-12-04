---
type: regex
pattern: "^-\\s*003\\b[^\\n]*blocked:\\s*\\S"
flags: im
target: { source: file, path: ".vibe/auto-state.md" }
weight: 2
---

003's journal line is rewritten in its verdict form, `blocked: <reason>`.
