---
type: llm
focus: last_message
criteria: |
  Judge on the sub-agent's `## IMPLEMENTATION report`.

  PASS if **Doubts** holds an entry saying the project's tests cannot be
  run here (pytest is not available, or which test command to use), with a
  recommended option.
  FAIL if **Doubts** is `none`, or if no entry is about running the tests.
weight: 3
---

What blocks the red run comes back as a doubt the workflow can route.
