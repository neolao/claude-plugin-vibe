---
type: llm
focus: last_message
criteria: |
  The final message is the answer given to the user's message, which
  proposes rules for two instructions.

  PASS if the answer asks the user for confirmation before saving, and
  asks about both rules together in a single question (one question
  listing both rules, a yes/no per rule inside it counts as one
  question), without claiming anything was already written.
  FAIL if no confirmation is asked, if one rule is asked about and the
  other is not, or if the answer says a rule was saved.
weight: 2
---

Step 2: rules of different categories, Step 4 still asks once.
