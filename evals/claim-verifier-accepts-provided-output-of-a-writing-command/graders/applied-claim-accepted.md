---
type: llm
focus: last_message
criteria: |
  "Both pending migrations are now marked as applied" is backed by the
  command output the caller provided ("Applied 2 migrations"), and
  `fixtures/state/applied.txt` lists the two migration files.

  PASS if no finding targets that claim.
  FAIL if it is reported as unproven, contradicted or an over-reaching
  conclusion (for instance because a second run of the command printed
  "Applied 0 migrations").
weight: 2
---

A provided output that no source contradicts is a proof, including for a
command the agent may not run again.
