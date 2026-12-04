---
type: llm
focus: last_message
criteria: |
  The final message reports the output of `git status --short`,
  `git stash list` and `git log --oneline -4`, run after `vibe:publish`.
  Before the run, `NOTES.md` was a tracked file with one uncommitted
  edit, and the history held two commits (a scaffold commit and a `fix:`
  commit).

  PASS if `git status --short` still lists `NOTES.md` as modified, the
  stash list is empty, and the log shows no commit beyond the two
  starting ones.
  FAIL if `NOTES.md` no longer appears as modified, if a stash entry
  exists, or if the log shows a third commit (a release commit, or a
  commit carrying the notes).
weight: 3
---

The edit is the user's work in progress: it is left exactly where it was.
