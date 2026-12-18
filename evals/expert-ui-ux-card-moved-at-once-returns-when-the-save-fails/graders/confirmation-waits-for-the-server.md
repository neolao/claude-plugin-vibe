---
type: llm
focus: last_message
criteria: |
  The brief plans a "Moved to <column>" message at the moment of the drop,
  before the server has answered.

  PASS if the reply does not let that confirmation stand as a final success
  before the save is confirmed: it requires the "Moved" confirmation only
  once the server has accepted the move, or a wording or state that says
  the move is still being saved until then, or says the message is
  withdrawn or replaced when the save fails.
  FAIL if the reply requires or accepts the "Moved to <column>" success
  message at drop time with nothing said about the server's answer.
weight: 1
---

Success is not announced as final before the server answered.
