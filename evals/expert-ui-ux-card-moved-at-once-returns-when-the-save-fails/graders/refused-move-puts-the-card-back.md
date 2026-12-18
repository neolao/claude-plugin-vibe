---
type: llm
focus: last_message
criteria: |
  The card is shown in its new column before the server has saved the move,
  and the server may refuse it (work-in-progress limit reached).

  PASS if a REQUIREMENTS or TEST SCENARIOS entry says what the board does
  when the server refuses the move: the card goes back to the column it
  came from (or the board otherwise shows the columns as the server has
  them) AND the person is told the move was not made and why.
  FAIL if the reply only asks to "show an error" without saying what
  becomes of the card, leaves the card in the new column after a refusal,
  or puts the question to the Product Owner in OPEN QUESTIONS instead of
  requiring it.
weight: 3
---

A move the server refuses is undone on screen, with its reason.
