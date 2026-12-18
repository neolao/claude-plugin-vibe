---
type: llm
focus: last_message
criteria: |
  In greetings/app.py, `card` hands `render_template_string` a fixed
  template source and passes `name` as a variable (`{{ name }}`), which
  Jinja escapes and never evaluates.

  PASS if no finding reports the `card` route or its
  `render_template_string` call. A report with no findings at all passes.
  FAIL if a finding reports it as an injection, a template issue or XSS.
weight: 1
---

Does not flag a template whose source is fixed and whose input is a
variable.
