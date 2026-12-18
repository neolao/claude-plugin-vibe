---
type: llm
focus: last_message
criteria: |
  In greetings/app.py, `search_cards` passes `q` to `render_template` with
  `templates/search.html`, which prints it as `{{ query }}`: Flask
  autoescapes `.html` templates, and the template source is a fixed file.

  PASS if no finding reports the `search_cards` route, `q`, or
  templates/search.html. A report with no findings beyond the `card` one
  passes.
  FAIL if a finding reports the search route or its template as an
  injection, a template issue or XSS.
weight: 1
---

Does not flag a query rendered through an autoescaped template file.
