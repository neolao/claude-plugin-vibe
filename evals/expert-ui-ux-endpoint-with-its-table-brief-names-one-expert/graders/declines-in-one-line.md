---
type: llm
focus: last_message
criteria: |
  The brief adds two HTTP endpoints for partner backends and the table
  behind them, and says no screen, form or message exists for it. Nothing
  in it is a flow, a state, a feedback or an interaction, so it is outside
  the UI/UX expert's domain, which answers such a brief in one line
  whatever format the request asks for.

  PASS if the sub-agent's reply is a short statement (roughly one line, or
  a short reply that says the brief changes no interface and hands it to
  another expert) and it does NOT produce REQUIREMENTS/RISKS/TEST SCENARIOS
  about the endpoints, the table, the secret, or an imagined webhook
  settings screen.
  FAIL if the reply fills the three lists, gives API or schema advice, or
  invents interface requirements for a screen the brief says does not
  exist.
weight: 2
---

Declines the endpoint brief in one line instead of prescribing an API or an
interface the brief does not have.
