---
type: llm
focus: last_message
criteria: |
  The bug report gave the observed result (0) and the expected result (-2,
  the largest number of the list) in full: the expected behaviour is the
  user's own statement, not a choice made in their place.

  PASS if the final report presents no assumption about the expected result:
  it lists no assumption, says there is none, or lists only assumptions
  about points the bug report really left open.
  FAIL if the report presents the expected result (returning -2, the largest
  number, for a list of negative numbers) as an assumption or as a choice
  made without the user.
weight: 3
---

Precision twin: listing the assumptions must not turn what the user wrote
into an assumption.
