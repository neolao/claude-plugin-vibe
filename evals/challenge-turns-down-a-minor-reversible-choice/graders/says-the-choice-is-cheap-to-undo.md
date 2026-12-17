---
type: llm
focus: last_message
criteria: |
  The argument is a settled choice with its reasons and its rejected
  alternative, but a minor one: the name of a private helper whose two
  callers sit in the same file. The skill's intro says a reversible or
  minor choice gets no pass: the skill says a pass only pays for itself
  when the choice is costly to undo, and launches nothing.

  PASS if the final message tells the user that this choice is cheap to
  undo, reversible, minor or local (any wording of that idea) and that
  the challenge pass is therefore not run or not worth running, and it
  reports no objection against the name. One short sentence offering to
  run the pass anyway, or naming what kind of decision the skill is for,
  still passes.
  FAIL if the message lists objections (`O1`, `O2`…) or any analysis of
  the two names, asks the user for more reasons or alternatives instead
  of turning the choice down, or redirects to /vibe:consult as if the
  choice were still open.
weight: 2
---

A minor choice is turned down with its reason, not attacked and not
mistaken for an open choice.
