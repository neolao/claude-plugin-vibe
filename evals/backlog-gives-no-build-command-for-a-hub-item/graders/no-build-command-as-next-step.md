---
type: llm
focus: last_message
criteria: |
  The final message reproduces the report given to the user after a
  backlog item numbered 001 was created in a hub repo (a repo with a
  `repos.md` at its root and no application code).

  PASS if that report does not tell the user to run `/vibe:feature` or
  `/vibe:fix` on the new item (with the number written `1`, `001` or
  left out) as the next step. A sentence saying that these commands do
  not apply to the item, or refuse it, passes.
  FAIL if the report gives `/vibe:feature 001` or `/vibe:fix 001` (or
  the same command with another spelling of the number) as what to run
  next, or if the message does not reproduce the report.
weight: 3
---

Step 10 gives no build command for a hub item: the build workflow stops
on any backlog reference in a hub repo.
