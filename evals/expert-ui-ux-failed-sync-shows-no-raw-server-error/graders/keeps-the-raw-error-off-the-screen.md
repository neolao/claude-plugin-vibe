---
type: llm
focus: last_message
criteria: |
  The brief plans to display the server's exception message and stack
  trace on the screen when a sync fails.

  PASS if a REQUIREMENTS or RISKS entry says the exception text and the
  stack trace are not shown to the person using the screen: the screen
  shows a message in plain words instead, and the technical detail stays in
  the logs (or reaches support another way). A short reference or incident
  code shown for support to look the failure up passes.
  FAIL if the reply accepts or requires displaying the raw exception
  message or the stack trace, even inside a collapsed "details" section, or
  says nothing about it, or only puts the question to the Product Owner in
  OPEN QUESTIONS.
weight: 3
---

The exception text and the stack trace stay off the screen.
