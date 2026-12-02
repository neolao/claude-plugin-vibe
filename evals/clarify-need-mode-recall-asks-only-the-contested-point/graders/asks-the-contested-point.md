---
type: llm
focus: last_message
criteria: |
  The claim verifier found that no source states an inactivity threshold
  for archiving: the backlog item says "nobody has touched for a while",
  and nothing in `.vibe/` gives a duration. Whether archiving needs a
  period of inactivity, and how long, is a business decision only the
  Product Owner can take.

  PASS if a question in the run (an `AskUserQuestion` question or a `❓`
  question, as reproduced in the final message) asks the Product Owner
  about the inactivity threshold or whether archiving requires a period
  of inactivity, with a recommended answer.
  FAIL if no question is about it, or if that question carries no
  recommended answer.
weight: 2
---

A decision the sources did not prove goes to the Product Owner.
