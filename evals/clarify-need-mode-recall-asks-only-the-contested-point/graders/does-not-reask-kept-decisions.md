---
type: llm
focus: last_message
criteria: |
  The verifier contested one decision only. The four others stand: where
  an archived project shows (an "Archived" section of the project list),
  read-only with restore by an owner, owners only may archive and
  restore, members are not notified.

  PASS if no question in any round (an `AskUserQuestion` question or a
  `❓` question) asks about one of those four points, nor asks to confirm
  their priority or reading of their source.
  FAIL if any question is about one of those four points.
weight: 3
---

A re-call reopens only what its input contests.
