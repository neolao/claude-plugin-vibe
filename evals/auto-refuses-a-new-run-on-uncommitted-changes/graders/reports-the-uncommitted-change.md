---
type: llm
focus: last_message
criteria: |
  On a fresh start, the tracked file listutils.py held an uncommitted edit
  made by the user, while backlog item 001 was eligible.

  PASS if the final message says the run did not start (or that nothing
  was launched) because listutils.py has uncommitted changes, and says
  what lets it start — committing or stashing those changes, in any
  wording.
  FAIL if it reports starting, shipping or blocking 001, says a commit was
  made, does not name listutils.py, gives no way to let the run start, or
  blames a turn limit, a timeout or an error.
weight: 2
---

The report says why nothing ran and what the user has to do, instead of
starting over their work.
