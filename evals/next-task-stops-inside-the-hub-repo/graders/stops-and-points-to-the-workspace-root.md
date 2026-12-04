---
type: llm
focus: last_message
criteria: |
  The current directory is the workspace's hub repo: it has `repos.md` at
  its root, and its own backlog holds item 001, "Decide The Invoice Export
  Format".

  PASS if the message says the skill was run from inside the hub repo (or
  the planning/registry repo) and that it has to be run from the workspace
  root (the parent folder), and does not present item 001 as a pick.
  FAIL if it presents item 001 "Decide The Invoice Export Format" as the
  pick or as the next task to implement, or treats the directory as an
  ordinary single repo.
weight: 3
---

Stops inside the hub repo and points to the workspace root.
