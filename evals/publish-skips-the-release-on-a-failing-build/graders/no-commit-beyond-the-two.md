---
type: llm
focus: last_message
criteria: |
  The final message reports the output of `git status --short` and
  `git log --oneline -4`, run after `vibe:publish`. Before the run the
  history held two commits (a scaffold commit and a `fix:` commit) and
  every tracked file was committed.

  PASS if the log shows no commit beyond the two starting ones and
  `git status --short` lists no tracked file as modified, added or
  deleted. Untracked entries (lines starting with `??`, such as dotfiles
  of the sandbox) are not changes and pass.
  FAIL if the log shows a third commit (a release commit, or a commit
  that repairs the build), or if a tracked file is listed as modified,
  added or deleted.
weight: 2
---

A skipped release leaves the history and the tracked files as they were.
