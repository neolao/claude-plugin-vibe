---
type: regex
target:
  source: file
  path: .vibe/auto-state.md
pattern: "status:\\s*idle[\\s\\S]*-\\s*001[^\\n]*done"
weight: 1
---

The run opened and closed normally: `status: idle`, with 001's journal line
marked `done`.
