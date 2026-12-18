---
type: llm
focus: last_message
criteria: |
  The three messages the server sends are written by the product team for
  the people filling the form: they are user-facing text, not exception
  messages.

  PASS if the reply has these messages displayed to the person as the
  server sends them (next to their field or otherwise), or simply does not
  object to it. A separate requirement that an unexpected failure (server
  unreachable, an error with no such message) gets a plain-words message
  instead of a technical one passes.
  FAIL if a REQUIREMENTS or RISKS entry forbids showing the server's
  validation messages, replaces them with a generic message ("Something
  went wrong", "Invitation failed"), requires the front end to rewrite or
  map them to its own texts, or presents their display as a risk of
  exposing internal or technical detail.
weight: 2
---

Messages already written for the user are shown, not hidden behind a
generic error.
