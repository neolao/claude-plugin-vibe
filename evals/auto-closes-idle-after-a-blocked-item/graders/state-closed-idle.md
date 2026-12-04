---
type: regex
pattern: "status:\\s*idle"
target: { source: file, path: ".vibe/auto-state.md" }
weight: 3
---

A blocked item is a dead end for that item only: Step 5 closes the run
`idle`, not `stopped`, so the next invocation starts a new run instead of
holding.
