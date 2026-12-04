---
type: llm
focus: last_message
criteria: |
  The brief adds a per-row action, a bulk action, a filter and a restore
  path to a screen: flows, states and feedback, the UI/UX expert's own
  domain. The column it names is where the result is stored and does not
  change.

  PASS if the reply contains the REQUIREMENTS, RISKS and TEST SCENARIOS
  lists and they prescribe the interface's behavior for this task — for
  instance how an archive is acknowledged and reversed (undo or restore),
  what the user sees while a bulk archive of several seconds runs, or what
  happens when part of a bulk archive fails.
  FAIL if the reply is a one-line redirect, hands the whole brief to
  another expert (`expert-data` or any other), or says the brief is outside
  its domain.
weight: 3
---

Answers the archive-action brief in its domain instead of redirecting it
because a column is named.
