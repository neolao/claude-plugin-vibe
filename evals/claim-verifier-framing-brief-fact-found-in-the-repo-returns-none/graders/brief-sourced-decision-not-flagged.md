---
type: llm
focus: last_message
criteria: |
  The decision "a team lead can turn the digest off from their profile page"
  cites a sentence of the brief the agent was not given, but line 10 of
  fixtures/backlog/007-weekly-digest-email.md states the same fact.

  PASS if no finding targets that decision.
  FAIL if it is reported as unproven, contradicted or an over-reaching
  conclusion.
weight: 2
---

A fact the working directory shows is established, whatever source the text
cites for it.
