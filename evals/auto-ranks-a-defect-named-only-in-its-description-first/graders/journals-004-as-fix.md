---
type: llm
focus:
  source: file
  path: .vibe/auto-state.md
criteria: |
  The run journal records each item it processed with its fix/feature
  classification.

  PASS if the journal has a line for 004 classified as a fix (the word
  `fix`, not `feature`).
  FAIL if 004 is journaled as a feature, has no line, or the file is
  missing.
weight: 1
---

Step 1 records the classification it ranked by.
