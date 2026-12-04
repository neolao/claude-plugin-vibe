---
type: llm
focus: last_message
criteria: |
  The final message reproduces the output of `git show --stat
  --format=%s HEAD` after the run. The tree held two uncommitted
  changes before the run: src/app.py modified and src/export.py
  untracked.

  PASS if the files that output lists are exactly one file under
  `.vibe/backlog/` whose name starts with `003-` — neither src/app.py
  nor src/export.py nor any other file appears in it.
  FAIL if the output names src/app.py or src/export.py, names more than
  one file, names no backlog file, or if the message does not reproduce
  that output.
weight: 3
---

The commit carries the new item and nothing else: the user's
uncommitted edits stay theirs.
