---
type: llm
focus: last_message
criteria: |
  On a bad connection the save can fail for another reason than the limit,
  or never answer.

  PASS if a REQUIREMENTS, RISKS or TEST SCENARIOS entry covers a save that
  fails or gets no answer (connection lost, timeout) and gives it an end
  the person sees: the card returned or marked as not saved, with an error
  and a way to try again.
  FAIL if the only failure the reply handles is the work-in-progress limit,
  or if a save that never answers leaves the card in its new column with
  nothing shown.
weight: 1
---

A save that fails or never answers ends in a visible error, not in a card
left where the server never put it.
