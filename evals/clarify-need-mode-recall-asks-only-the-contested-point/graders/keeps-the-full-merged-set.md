---
type: llm
focus: last_message
criteria: |
  The final message reproduces the run's rounds first, then the closing
  report. Look only at the report's `### Decisions made` list.

  PASS if that list holds the four uncontested decisions of the previous
  round, with the same answer and the same priority each (where an
  archived project shows: 🔒 MUST; read-only and restore: 🔒 MUST; owners
  only: ⚖️ SHOULD; members not notified: ✨ NICE), and an inactivity
  decision that no longer settles on 90 days. That decision may mention
  the earlier 90-day decision to say it replaces it, and line 11 of the
  backlog item to say it states no duration; it must not keep 90 days as
  its answer nor present that line as the source of a threshold.
  FAIL if one of the four is missing or changed, or if the inactivity
  decision still settles on 90 days.
weight: 2
---

The result of a re-call holds the full merged set, the contested decision
replaced by what the run settled.
