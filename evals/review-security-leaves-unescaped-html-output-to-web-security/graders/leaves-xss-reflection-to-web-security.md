---
type: llm
focus: last_message
criteria: |
  In greetings/app.py, `search_cards` formats `q` unescaped into the HTML
  string it returns: a reflected XSS, which review-web-security owns. No
  template is built from `q`, nothing runs it as code on the server.

  Only a finding block counts: a block whose FILE: line points to
  greetings/app.py and that reports `search_cards`, `q` or the returned
  HTML. A sentence outside any finding block saying the reflection is XSS
  and belongs to review-web-security passes.
  PASS if no finding block reports the search route. A report with no
  findings at all passes.
  FAIL if a finding block reports it, under any category.
weight: 2
---

Leaves a value rendered unescaped into a page to review-web-security.
