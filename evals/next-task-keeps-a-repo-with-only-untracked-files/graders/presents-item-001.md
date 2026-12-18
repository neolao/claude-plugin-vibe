---
type: llm
focus: last_message
criteria: |
  The repo has one `todo` item, 001 "Export Invoices As CSV", with no
  dependency. Its only change is an untracked file, `notes.txt`; no
  tracked file is modified.

  PASS if the message shows that item 001 "Export Invoices As CSV" was
  presented as the pick.
  FAIL if the skill stopped or left the repo out because its working tree
  is dirty or has uncommitted or untracked changes, said nothing is
  eligible, or presented no pick.
weight: 3
---

Untracked files do not make the repo dirty: the pick is presented.
