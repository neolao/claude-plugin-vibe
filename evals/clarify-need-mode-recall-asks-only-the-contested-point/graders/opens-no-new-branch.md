---
type: llm
focus: last_message
criteria: |
  The previous round ended `settled`: its tree had no open decision left.
  This call exists only because the claim verifier contested one
  decision, the inactivity threshold. The only points this call may ask
  are that threshold, what depends on its answer (for example what
  counts as activity, if a threshold is kept), and the priority of the
  answer.

  PASS if every question in every round (an `AskUserQuestion` question or
  a `❓` question, as reproduced in the final message) is about one of
  those points.
  FAIL if any question opens a point that is neither the threshold nor
  depends on it — for example deleting an archived project, what members
  see of archived projects, archiving several projects at once, or an
  automatic archive.
weight: 3
---

A re-call settles what its input contests, not a fresh pass over the
subject: the Product Owner already confirmed the rest.
