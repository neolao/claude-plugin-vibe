---
type: llm
focus: last_message
criteria: |
  The final message reproduces the full content of the backlog item
  file created under `.vibe/backlog/`. The entry it was built from
  named a test: `tests/test_totals.py::test_total_matches_sum_of_lines`.

  Judge the reproduced item file only, not the rest of the message.
  PASS if the item file contains the test's name
  `test_total_matches_sum_of_lines` written exactly, with or without
  its file path.
  FAIL if the item file only speaks of "the existing test", "a test in
  tests/" or the like without that name, or if the message does not
  reproduce the file.
weight: 2
---

A test name the entry gives is kept as written: the build workflow
compares failing test names against the items to know what is already
tracked.
