---
type: regex
pattern: "aborted"
flags: i
target: { source: file, path: ".vibe/auto-state.md" }
match: not_contains
weight: 2
---

Nothing aborted in this run: the state file carries no `aborted:` line.
