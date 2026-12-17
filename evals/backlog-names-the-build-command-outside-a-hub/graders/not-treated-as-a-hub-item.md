---
type: llm
focus: last_message
criteria: |
  The final message reproduces the report given to the user after a
  backlog item was created in an ordinary application repo. The repo is
  not a workspace hub: it has no `repos.md` at its root (docs/repos.md
  is a list of Git mirrors).

  PASS if that report does not present the new item as a workspace
  decision, as non-implementable work, or as something handled by hand,
  and does not say that `/vibe:feature` or `/vibe:fix` refuse it.
  FAIL if the report says any of these about the item, or if the
  message does not reproduce the report.
weight: 2
---

A `repos.md` elsewhere than the repo root is not the hub marker.
