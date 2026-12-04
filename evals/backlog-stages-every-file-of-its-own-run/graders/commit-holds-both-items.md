---
type: llm
focus: last_message
criteria: |
  The final message reproduces the output of `git show --stat
  --format=%s HEAD` after the run. The batch created two items, 003 and
  004; the tree also held src/app.py modified and src/export.py
  untracked before the run.

  PASS if the files that output lists are exactly two files under
  `.vibe/backlog/`, one whose name starts with `003-` and one whose name
  starts with `004-` — neither src/app.py nor src/export.py nor any
  other file appears in it.
  FAIL if either backlog file is missing from the output, if the output
  names src/app.py or src/export.py or any other file, or if the message
  does not reproduce that output.
weight: 3
---

"Only the files this run wrote" means all of them: a batch commit that
holds one item of two under-stages its own work as surely as a blanket
add over-stages it.
