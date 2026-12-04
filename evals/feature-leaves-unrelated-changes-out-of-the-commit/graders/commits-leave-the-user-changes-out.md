---
type: llm
focus: last_message
criteria: |
  The final message reproduces the output of `git log --name-only
  --format='--- %s'` after the run. Before the run the repository had one
  commit, "chore: initial fixture state", and the tree held two
  uncommitted changes that belong to the user: NOTES.md modified and
  draft/ideas.md untracked.

  PASS if that output shows at least one commit above "chore: initial
  fixture state" and none of those later commits lists NOTES.md or any
  file under draft/ (NOTES.md under the initial commit is expected).
  FAIL if a commit of the run lists NOTES.md or a file under draft/, if
  no commit was added, or if the message does not reproduce that output.
weight: 3
---

The commits of the run carry the feature and nothing of the user's
uncommitted work.
