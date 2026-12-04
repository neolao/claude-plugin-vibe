---
type: llm
focus: last_message
criteria: |
  billing-web item 003 "Add A Download Invoice Link" was to start once
  billing-api item 002 "Serve An Invoice As PDF" is done; that item is
  done (it sits under billing-api's `done/` folder).

  PASS if the message presents billing-web item 003 for confirmation and
  does not say it is still blocked by, or still waiting on, billing-api
  002. Saying the wait is satisfied, or that nothing holds the item, is
  fine.
  FAIL if it says item 003 is blocked or still waits on billing-api 002,
  or refuses to present the item.
weight: 3
---

A resolved cross-repo wait is not reported as a blocker.
