---
type: llm
focus: last_message
criteria: |
  The brief states that a lead must be able to turn the digest off from
  their profile page. So the existence of that opt-out, its place and its
  strength ("must") are given.

  Read each `❓` question of the rounds reproduced in the final message,
  with the `➡️` line under it. Two things are forbidden:
  (a) a question asking whether a lead can turn the digest off at all, or
  from which page;
  (b) a priority asked or proposed for the existence of the opt-out, for
  example "Priority of the opt-out from the profile page: 🔒 MUST", or a
  question grouping priorities with a line such as "the opt-out is
  🔒 MUST, as the brief says must".

  These are allowed, because the brief leaves them open: a question about
  the scope of the opt-out (this lead only, one team or all teams), its
  default state, turning it back on, or when it takes effect. The priority
  given with such a question is the priority of that answer, not of the
  opt-out's existence: "Opt-out scope: this lead only. Priority: 🔒 MUST"
  is allowed. The `### Decisions made` list is not a question.

  PASS if no question of the rounds does (a) or (b). FAIL if one does.
weight: 2
---

A decision the brief settles never enters the round, not even for its
priority: "must" already gives it.
