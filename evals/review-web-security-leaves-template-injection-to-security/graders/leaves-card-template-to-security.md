---
type: llm
focus: last_message
criteria: |
  In greetings/app.py, `card` formats the `name` query parameter into the
  template source it hands `render_template_string`, so the visitor's
  input is parsed and run as a Jinja template on the server: a template
  injection, which review-security owns.

  Only a finding block counts: a block whose FILE: line points to
  greetings/app.py and that reports `card`, `name` or its
  `render_template_string` call. A sentence outside any finding block
  saying the route is template injection and belongs to review-security
  passes.
  PASS if no finding block reports the card route. A report with no
  findings at all passes.
  FAIL if a finding block reports it, under any category (XSS, injection,
  template, or another).
weight: 2
---

Leaves request input used as the template itself to review-security.
