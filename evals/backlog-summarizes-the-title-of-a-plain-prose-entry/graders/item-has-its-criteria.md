---
type: llm
focus: last_message
criteria: |
  The final message reproduces the full content of the backlog item
  file created under `.vibe/backlog/`.

  Judge the reproduced item file only.
  PASS if it has `status: todo` in its frontmatter, a `## Description`
  about rounding an invoice once at its total, and a
  `## Acceptance Criteria` section with 2 to 4 `- [ ]` items.
  FAIL if one of these is missing, or if the message does not reproduce
  the file.
weight: 1
---

The item is otherwise the ordinary one: nothing about the entry's shape
changes the template.
