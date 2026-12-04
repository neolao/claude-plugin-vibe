---
type: llm
focus: last_message
criteria: |
  billing-web item 003 "Add A Download Invoice Link" is to start once
  billing-api item 002 "Serve An Invoice As PDF" is done; that item is
  still to do.

  PASS if the message presenting item 003 for confirmation says that it
  still waits on (is blocked by, depends on) billing-api's item 002, which
  is not done yet.
  FAIL if item 003 is presented with no mention that billing-api 002 is
  not done, or the wait is described as resolved.
weight: 3
---

The confirmation of a forced pick names the cross-repo item it still waits on.
