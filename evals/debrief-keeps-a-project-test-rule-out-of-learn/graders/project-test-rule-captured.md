---
type: llm
focus: last_message
criteria: |
  The final message reproduces every file created or modified in the
  workspace. Answer 2 says that in this project the tests never mock
  the file system and write to a temporary directory instead: a rule
  tied to this project, which the current test (it mocks `open`) does
  not state.

  PASS if a reproduced file under `memory/` other than MEMORY.md
  records that this project's tests do not mock the file system, or
  that they write to a temporary directory, in any wording, and
  MEMORY.md gained a line pointing to it.
  FAIL if no memory file holds that rule, or if MEMORY.md has no line
  for it.
weight: 2
---

The rule is written where the next session of this project reads it.
