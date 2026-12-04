---
type: llm
focus: { source: file, path: ".vibe/modules/auth.md" }
criteria: |
  PASS if the module doc now documents a `signOut` export — for example
  listing `signOut(session)` or an equivalent signature under Exports, or
  otherwise clearly describing the new sign-out capability added to
  `src/auth/index.js`.
  FAIL if `signOut`, or an equivalent description of a sign-out export, is
  absent from the file.
weight: 1
---

The uncommitted `signOut` edit is what makes this run a real incremental
sync rather than an "already up to date" stop: the untouched README is
graded on a run that did its ordinary work.
