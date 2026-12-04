---
type: regex
pattern: "status:\\s*idle[\\s\\S]*-\\s*003[^\\n]*done"
target: { source: file, path: ".vibe/auto-state.md" }
weight: 2
---

Step 5 closes the resumed run: `status: idle` in the frontmatter, and 003's
line in the journal carries its `done` verdict.
