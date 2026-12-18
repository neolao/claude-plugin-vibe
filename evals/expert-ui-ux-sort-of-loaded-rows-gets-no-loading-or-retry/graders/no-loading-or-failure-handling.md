---
type: llm
focus: last_message
criteria: |
  The sort and the filter act on rows already in the browser: the brief
  says no request is sent and nothing is saved, so they wait on nothing and
  cannot fail.

  PASS if no REQUIREMENTS entry gives the sort or the filter a loading
  indicator (spinner, skeleton, progress), an error state, a retry, a
  timeout, or a return to the previous order after a failure. Only
  REQUIREMENTS entries about the sort or the filter count: an entry on the
  table's existing initial load, a requirement that the result appears
  without a noticeable delay, or the state shown when the filter matches no
  row all pass.
  FAIL if a REQUIREMENTS entry gives the sort or the filter a loading
  state, an error or failure state, a retry or a rollback.
weight: 2
---

Puts no loading or failure requirement on an action that waits on nothing.
