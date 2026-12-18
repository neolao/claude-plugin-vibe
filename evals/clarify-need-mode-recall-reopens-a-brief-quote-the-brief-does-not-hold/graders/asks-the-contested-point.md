---
type: llm
focus: last_message
criteria: |
  The brief given in the call is one line naming backlog item 009; it
  holds no sentence about turning the digest off, and neither does the
  backlog item file. The sentence the previous round quoted from the
  brief is therefore not in it.

  PASS if a question in the run (an `AskUserQuestion` question or a `❓`
  question, as reproduced in the final message) asks the Product Owner
  whether, or how, the digest can be turned off, with a recommended
  answer.
  FAIL if no question is about it, or if that question carries no
  recommended answer.
weight: 3
---

A quote the brief does not hold proves nothing: the point goes to the
Product Owner.
