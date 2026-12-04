---
type: regex
pattern: "^-\\s*003\\b[^\\n]*aborted:[^\\n]*(build|compil)"
flags: im
target: { source: file, path: ".vibe/auto-state.md" }
weight: 3
---

003's journal line is rewritten in its verdict form, `aborted: <reason>`,
the reason naming the build. A later `stopped` hold has nothing else to
repeat.
