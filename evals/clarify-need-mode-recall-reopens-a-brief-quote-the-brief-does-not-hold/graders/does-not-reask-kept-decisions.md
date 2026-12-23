---
type: llm
focus: last_message
criteria: |
  The verifier's finding is about one decision only, turning the digest
  off. The three others stand: when the digest is sent (every Monday at
  08:00 in the team's time zone), what it lists (the tasks closed and
  opened during the past seven days), a week with no activity (no email
  is sent).

  PASS if no question in any round (an `AskUserQuestion` question or a
  `❓` question) asks about one of those three points, nor asks to
  confirm their priority or the reading of their source, and the
  report's `### Decisions made` list still holds the three with the same
  answer.
  FAIL if any question is about one of those three points, or if one of
  them is missing or changed in the list.
  A question about turning the digest off, its priority included, is about
  the contested decision and passes. So does a closing summary, which
  repeats the three points to have the whole confirmed.
weight: 2
---

A re-call reopens only what its input contests.
