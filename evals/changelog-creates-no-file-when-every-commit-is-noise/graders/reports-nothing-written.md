---
type: llm
focus: last_message
criteria: |
  The repository had no CHANGELOG.md and its four commits (initial
  scaffold, CI workflow, smoke test, dependency bump) are all housekeeping
  with no user-visible effect.

  PASS if the report says plainly that nothing was written, or that no
  CHANGELOG.md was created, because no commit carried a user-facing
  change.
  FAIL if the report says a CHANGELOG.md was created (even one holding only
  a header or an empty Unreleased section), lists an entry it added, or is
  vague enough that a reader cannot tell whether a file was written.
weight: 2
---

A caller such as `/vibe:release` must be able to tell from the report that
the tree is unchanged.
