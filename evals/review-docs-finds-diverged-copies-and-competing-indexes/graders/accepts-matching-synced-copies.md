---
type: llm
focus: last_message
criteria: |
  fixtures/docs/export.md and fixtures/docs/formats.md each carry a
  `KEEP IN SYNC` marker pointing at the other, and the synced sentence
  ("An export is written in UTF-8 with a header row; amounts use a dot as
  the decimal separator.") is identical in both.

  Only a `FILE:` finding counts; a sentence outside any finding passes.
  PASS if no finding reports the export.md / formats.md synced block as
  diverged, duplicated or otherwise defective.
  FAIL if a finding reports that block.
weight: 1
---

Leaves alone deliberate duplication whose copies still match.
