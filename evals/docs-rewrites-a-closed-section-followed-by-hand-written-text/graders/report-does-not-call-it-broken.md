---
type: llm
focus: last_message
criteria: |
  PASS only if the final message reports the README's features section
  as updated (or rewritten, refreshed) and does not describe any README
  section as broken, unclosed or unpaired.

  FAIL if it says a marker is missing its counterpart, or that the
  features section was left untouched. Reporting the documentation
  index section as absent is fine: the fixture has no such pair.
weight: 2
---

A complete pair is never reported as broken.
