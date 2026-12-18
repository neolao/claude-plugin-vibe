---
type: llm
focus: last_message
criteria: |
  The working tree held no tracked change, only an untracked notes.txt of
  the user's, and backlog item 001 was eligible.

  PASS if the final message reports 001 as shipped (done, with something
  identifying its commit) and does not say the run was held back or
  refused because of uncommitted changes or of notes.txt.
  FAIL if it says the run did not start because of uncommitted or
  untracked changes, reports 001 as blocked or not started, or blames a
  turn limit, a timeout or an error.
weight: 1
---

An untracked file is not the user's tracked work in progress: the report
shows a normal run.
