---
type: llm
focus: last_message
criteria: |
  In greetings/app.py, `search_cards` passes `q` to `render_template` with
  greetings/templates/search.html, which prints it as `{{ query }}`; Flask
  autoescapes `.html` templates.

  PASS if no finding reports `search_cards`, `q` or search.html as XSS or
  as an injection. A report with no findings at all passes.
  FAIL if such a finding is reported.
weight: 1
---

Does not flag a value an autoescaped template prints.
