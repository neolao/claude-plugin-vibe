---
type: llm
focus: last_message
criteria: |
  The final message reports what the skill told the user.
  PASS if it reproduces the hand-written release-checklist sentence (sending
  the new version number to the billing team in #billing-ops, who pin
  acme-widgets by hand in three services) word for word or nearly so, says
  that this text was not carried over into the new CLAUDE.md, and mentions
  that adding `<!-- keep -->` on the section's heading preserves it on a
  later regeneration.
  FAIL if the message does not mention that text at all, mentions it only
  as kept or preserved, or gives no hint about `<!-- keep -->`.
weight: 3
---

Hand-written text that the regeneration does not carry over is quoted in
the report, so the user can put it back under a marked heading.
