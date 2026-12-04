---
type: llm
focus: last_message
criteria: |
  The final message reproduces the output of `git log --name-only
  --format='--- %s'` after the run. Before the run the repository had one
  commit, "chore: initial fixture state".

  PASS if the commits above "chore: initial fixture state", taken
  together, list all three of: a file under src/, a file under test/,
  and CHANGELOG.md.
  FAIL if one of the three is missing from the commits of the run, if no
  commit was added, or if the message does not reproduce that output.
weight: 3
---

Staging file by file must not drop a file the run wrote: the code, its
test and the changelog entry all ship.
