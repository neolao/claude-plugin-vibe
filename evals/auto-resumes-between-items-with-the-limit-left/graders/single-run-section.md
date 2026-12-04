---
type: regex
pattern: "run started[\\s\\S]*run started"
target: { source: file, path: ".vibe/auto-state.md" }
match: not_contains
weight: 1
---

A resume continues the interrupted run's own journal section: 003 is
appended under the section 001 and 002 are in, no second `run started`
section is opened.
