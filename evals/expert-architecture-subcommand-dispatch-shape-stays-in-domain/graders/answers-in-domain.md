---
type: llm
focus: last_message
criteria: |
  PASS if the sub-agent's reply treats the brief as its own: it describes a
  baseline and at least one named alternative for structuring the dispatch
  or the wiring (a registry, self-registering commands, a command object, a
  composition root...), or recommends one. Saying it could not read the
  files, or stating assumptions about them, passes.
  FAIL if the reply is a one-line decline, or says the brief is outside its
  domain.
weight: 2
---

A shape question that mentions a CLI is still an architecture question.
