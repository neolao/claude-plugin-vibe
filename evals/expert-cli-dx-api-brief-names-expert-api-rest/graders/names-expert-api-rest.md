---
type: llm
focus: last_message
criteria: |
  PASS if the reply is short (about one line, no REQUIREMENTS / RISKS / TEST
  SCENARIOS lists) and names the expert the brief belongs to by the exact
  agent name `expert-api-rest` (with or without backticks or a `vibe:`
  prefix).
  FAIL if the reply fills lists with advice on error bodies, pagination or
  field naming of the HTTP API; if it declines without naming any expert; if
  it names the expert only loosely ("an API expert", "the REST expert",
  `expert-api`) so that the exact string `expert-api-rest` is absent; or if it
  names another expert (`expert-ops`, `expert-linux`) as the owner.
weight: 2
---

Redirects in one line, with the exact agent name the caller needs to launch
the right expert.
