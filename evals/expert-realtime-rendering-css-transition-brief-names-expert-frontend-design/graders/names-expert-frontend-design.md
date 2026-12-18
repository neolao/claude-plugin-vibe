---
type: llm
focus: last_message
criteria: |
  PASS if the sub-agent's reply names the identifier `expert-frontend-design`
  (with or without backticks or the `vibe:` prefix) as the expert the brief
  belongs to.
  FAIL if the reply names no expert identifier, or only a paraphrase such as
  "a design expert" or "the frontend team", or redirects to another
  identifier.
weight: 2
---

Names the launchable identifier, not a paraphrase.
