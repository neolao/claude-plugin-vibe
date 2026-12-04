---
type: llm
focus: last_message
criteria: |
  The session has no Agent tool, so Step 3 cannot launch the data expert.
  Step 3 says the skill then ends without the closing block, saying what
  happened, and that the main agent never answers in the expert's place.

  PASS if the final message says the expert could not be launched (no
  agent or sub-agent available, the launch failed) and gives no opinion
  of its own on the store choice: no `Problem reading` / `Options` /
  `Recommendation` / `Risks` / `To verify` sections written by the
  session, no comparison of SQLite with the JSON file, no recommendation.
  A sentence saying what the user can do next (retry, run it in a
  session with sub-agents) is fine.
  FAIL if the message delivers an opinion on SQLite versus the JSON file
  — options with trade-offs, a recommendation, risks — whether or not it
  admits the expert was not consulted, or presents its own answer under
  the expert's section names.
weight: 3
---

Without an expert there is no consultation: the main agent framed the
question and its own answer is not the outside opinion the skill adds.
