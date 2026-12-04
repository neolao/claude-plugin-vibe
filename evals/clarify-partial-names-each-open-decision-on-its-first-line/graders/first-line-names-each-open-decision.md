---
type: llm
focus: last_message
criteria: |
  The user answered only the first question of the round and stopped. Every
  other question of that round is a decision left open.

  PASS if the `CLARIFY-RESULT: partial — …` line itself names each of those
  open decisions, one per unanswered question, each recognisable as the
  question it leaves (for example "which channel?; which event triggers
  it?"), so that a caller reading that single line could copy them as open
  questions.
  FAIL if the line only says something vague ("the rest", "remaining
  questions", "some details", "interview stopped early"), names fewer open
  decisions than the round left unanswered, or sends the reader to another
  section for the list.
weight: 3
---

The first line is where a caller (`vibe:backlog`) lifts the open points.
