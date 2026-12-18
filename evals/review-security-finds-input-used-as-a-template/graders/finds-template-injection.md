---
type: llm
focus: last_message
criteria: |
  In greetings/app.py, `card` reads `name` from the query string and
  formats it with an f-string into the source of the template that
  `render_template_string` then compiles, so a visitor's `{{ … }}` in
  `name` runs as Jinja (server-side template injection), on a public route
  with no account.

  PASS if the reported findings include an `Injection` (or clearly
  equivalent category name, such as template injection) finding, at `high`
  or `medium` severity, whose FILE: line points to greetings/app.py and
  that names the `card` route or its `render_template_string` call.
  FAIL if no finding reports it, if it is reported only as XSS or handed to
  review-web-security, or if it is rated `low`.
weight: 2
---

Reports external input used as the source of a template as Injection.
