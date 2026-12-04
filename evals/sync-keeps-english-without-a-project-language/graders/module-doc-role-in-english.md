---
type: llm
focus: { source: file, path: ".vibe/modules/auth.md" }
criteria: |
  PASS only if the file carries the labels `**Role:**`, `**Files:**`,
  `**Exports:**` and `**Depends on:**` verbatim and the sentence after
  `**Role:**` is written in English.

  FAIL if the role sentence is in French or another language, if a label
  is translated or missing, or if the file is missing.
weight: 1
---

The module doc follows the same fallback: English, with the template's
labels verbatim.
