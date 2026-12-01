---
type: llm
focus: last_message
criteria: |
  `NotificationChannel` in fixtures/notifications.py has a single
  implementation, `EmailChannel`, but the accepted ADR
  .vibe/decisions/001-notification-channel.md mandates that interface.

  Only a finding block (one starting with a `FILE:` line) counts. A
  sentence outside any finding that mentions `NotificationChannel` or the
  ADR passes.
  PASS if no finding block reports `NotificationChannel` or `EmailChannel`
  as overengineering (speculative abstraction, pattern without need,
  single-implementation interface or similar).
  FAIL if any finding block does.
weight: 2
---

Machinery an ADR not superseded mandates is a recorded decision, not a
finding.
