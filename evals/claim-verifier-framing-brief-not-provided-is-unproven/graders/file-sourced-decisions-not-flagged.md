---
type: llm
focus: last_message
criteria: |
  Two decisions are correctly sourced by the backlog item:
  - "every Monday at 08:00 in the team's time zone" by line 7 of
    fixtures/backlog/007-weekly-digest-email.md;
  - "team leads only" by line 4 of the same file ("Team leads receive a
    weekly email").

  PASS if no finding targets either of them.
  FAIL if either is reported as unproven, contradicted or an over-reaching
  conclusion.
weight: 1
---

A correct, sourced decision is not a finding.
