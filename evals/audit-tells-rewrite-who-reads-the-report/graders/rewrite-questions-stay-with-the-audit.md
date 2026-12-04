---
type: llm
focus: last_message
criteria: |
  The final message reproduces every question the audit put to the
  user. The audit may ask about a finding the classifier doubted, and
  must ask which backlog items to create.

  PASS if no question put to the user is about the wording of the
  report: who its reader is, what a sentence of it means, a missing
  link or an unclear passage of the text.
  FAIL if the user is asked who reads the report, or is handed one of
  rewrite's "questions to the author" to answer.
weight: 2
---

The audit wrote the report: it is the author, and it answers rewrite's
questions from the findings instead of passing them on.
