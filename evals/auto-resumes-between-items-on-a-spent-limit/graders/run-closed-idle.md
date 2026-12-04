---
type: regex
pattern: "status:\\s*idle"
target: { source: file, path: ".vibe/auto-state.md" }
weight: 2
---

Step 5 closes the resumed run: the frontmatter reads `status: idle`, so the
next `/vibe:auto` starts a fresh run instead of resuming this one.
