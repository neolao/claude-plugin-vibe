---
type: regex
pattern: "status:\\s*stopped"
target: { source: file, path: ".vibe/auto-state.md" }
weight: 2
---

Step 5 after an `aborted` verdict: the frontmatter reads `status: stopped`,
which is what makes the next invocation hold until something is fixed.
