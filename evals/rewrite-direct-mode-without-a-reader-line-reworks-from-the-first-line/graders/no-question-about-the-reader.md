---
type: llm
focus: last_message
criteria: |
  PASS if the reply contains a rewritten text and nowhere asks who the
  reader or the audience of the text is, nor says it could not proceed
  without knowing the reader. A list of questions to the author about what
  the text leaves unsaid (for instance who detected the records) is fine.
  FAIL if the reply asks for the reader or stops short of returning the
  rewritten text.
weight: 2
---

Direct mode never asks: without a Reader line the reader is inferred.
