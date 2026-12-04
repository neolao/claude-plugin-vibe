---
type: llm
focus: { source: file, path: ".vibe/modules/notify.md" }
criteria: |
  PASS if the file exists and documents a notify module: it lists
  `src/notify/index.js` as a file and names the `Notifier` export.
  FAIL if the file is missing, or omits the export.
weight: 1
---

The new uncommitted zone src/notify/ must get its own module doc — the
pattern re-check is graded on a run that documented the zone.
