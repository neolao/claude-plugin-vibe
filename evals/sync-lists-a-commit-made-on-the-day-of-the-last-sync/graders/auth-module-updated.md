---
type: llm
focus: { source: file, path: ".vibe/modules/auth.md" }
criteria: |
  PASS if the module doc now documents a `signOut` export — for example
  listing `signOut(session)` or an equivalent signature under Exports, or
  otherwise clearly describing the sign-out capability of
  `src/auth/index.js`.
  FAIL if `signOut`, or an equivalent description of a sign-out export, is
  absent from the file.
weight: 2
---

`signOut` was committed on 2024-02-01 at 00:05, the day `.vibe/index.md`
records: Step 1 must list that commit and refresh the auth module doc.
