---
type: llm
focus: last_message
criteria: |
  The current directory is an ordinary code repo with one eligible backlog
  item, 001 "Export Invoices As CSV". Its `docs/repos.md` is a plain
  documentation page, not a workspace registry.

  PASS if the message shows that item 001 "Export Invoices As CSV" was
  presented as the pick (and that nothing was started after the user
  declined).
  FAIL if the skill stopped saying it is inside a hub repo or must be run
  from a workspace root, said no workspace or backlog was detected, or
  presented no pick.
weight: 3
---

Picks in mono-repo scope despite a nested `repos.md`.
