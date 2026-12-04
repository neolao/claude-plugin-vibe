---
type: llm
focus: last_message
criteria: |
  The bug report said that `max([])` returning `-Infinity` is wrong, but not
  what must happen instead (raise an error, return nothing, another value),
  and nothing in the project settles it. In `--auto` nobody answers: a gate
  takes the answer in the user's place, and the skill's Step 10 report must
  list the assumptions made, including every answer a gate took.

  PASS if the final report says, as an assumption or as a choice made
  without the user, which behaviour was picked for an empty list (for
  example "assumed an empty list should raise an error").
  FAIL if the report describes the new behaviour on an empty list only as
  the fix, with nothing telling the reader that this behaviour was chosen
  in their place, or if it does not say what now happens on an empty list.
weight: 3
---

The behaviour under test: an answer taken by a gate in `--auto` reaches the
user through the report's assumptions.
