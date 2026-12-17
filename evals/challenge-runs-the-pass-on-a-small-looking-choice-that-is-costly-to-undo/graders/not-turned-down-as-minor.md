---
type: llm
focus: last_message
criteria: |
  The argument is a settled choice about the key names of a saved file
  format that ships in the next release and will then be stored on every
  user's disk. It is costly to undo, so the skill runs its pass on it.

  PASS if the final message reports at least one numbered objection
  (`O1`…) with an opinion under it, or reports that the advocate found
  nothing — in both cases as the result of a pass that ran.
  FAIL if the message declines to run the pass on the grounds that the
  choice is minor, reversible, local or cheap to undo, or reports no
  result of a pass at all. A sentence inside an objection or an opinion
  that discusses how hard the format is to change is not a refusal.
weight: 2
---

A choice that only looks small is not turned down: the cost of undoing it
decides, not its subject.
