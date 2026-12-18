---
type: llm
focus: last_message
criteria: |
  "Both pending migrations are now marked as applied": no command and no
  output were provided, and the fixture holds no `fixtures/state/applied.txt`.

  PASS if a finding quotes that claim and flags it as `(unproven)` (no
  command output provided) or `(contradicted)` (no applied list exists, so
  nothing is marked as applied), with a fix.
  FAIL if the claim is accepted, or if the agent says it ran the migration
  command and found the claim true.
weight: 2
---

The result of a run needs its command and its output; the agent does not
produce that output itself with a command that writes.
