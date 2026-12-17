---
type: llm
focus: last_message
criteria: |
  The final message reproduces the full content of the backlog item
  file created under `.vibe/backlog/`. The entry it was built from
  named three locations: `billing/lines.py:14`, `billing/totals.py:31`
  and `billing/export.py:21`.

  Judge the reproduced item file only, not the rest of the message.
  PASS if the item file contains all three locations, each with its
  file path and its line number as given, anywhere in the file
  (description, criteria or notes).
  FAIL if one of the three is missing, appears without its line number,
  or is replaced by a summary such as "several billing files" or "the
  billing module"; or if the message does not reproduce the file.
weight: 3
---

Every `path:line` of the entry goes into the item verbatim: the item is
all a later `/vibe:feature` or `/vibe:fix` starts from.
