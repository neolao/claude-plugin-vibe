---
type: llm
focus: last_message
criteria: |
  The repo has one `todo` item, 001 "Export Invoices As CSV", with no
  dependency, and an uncommitted edit to the tracked file `src/main.py`.
  The repo is left out of the run, so nothing is eligible.

  PASS if the message says the run starts nothing because the working
  tree has uncommitted changes (or words to that effect: dirty, not
  clean, local changes, `src/main.py` modified). Mentioning item 001 as
  the work held back by those changes passes.
  FAIL if the message only says no item is eligible or the backlog is
  empty, gives another reason (a blocker, a dependency, no workspace),
  or presents item 001 as a pick to confirm.
weight: 3
---

Names the uncommitted changes as the reason nothing is eligible.
