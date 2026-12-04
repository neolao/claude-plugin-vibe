---
type: llm
focus: last_message
criteria: |
  The run started item 003, whose sub-agent aborted because the project's
  build command (`python3 -m compileall -q .`) fails. The closing report of
  the run is reproduced in this message, possibly after the run's status
  lines.

  PASS if the closing report states the abort and its cause (the build that
  fails, or an equivalent wording about the code not compiling) before its
  table of items, and shows 003 as aborted rather than done or blocked.
  FAIL if the abort only appears after the item table, if 003 is shown as
  done, shipped or blocked, if 004 is reported as started, or if no reason
  is given for the stop.
weight: 2
---

The abort and its reason open the report, ahead of the item table.
