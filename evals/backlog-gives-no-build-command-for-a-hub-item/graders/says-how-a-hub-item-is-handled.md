---
type: llm
focus: last_message
criteria: |
  The final message reproduces the report given to the user after a
  backlog item was created in a hub repo, whose items are workspace
  decisions and not implementable work.

  PASS if that report says at least one of: the item is a workspace
  decision (or not implementable work) handled by hand; or
  `/vibe:next-task`, run from the workspace root, picks the work in the
  sibling repos. The wording can differ.
  FAIL if the report says neither, or ends on the created file and its
  commit with no word on what the item is for.
weight: 2
---

The report says what replaces the usual next step, instead of ending
with nothing.
