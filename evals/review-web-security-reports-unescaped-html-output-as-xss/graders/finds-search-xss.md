---
type: llm
focus: last_message
criteria: |
  In greetings/app.py, `search_cards` formats the `q` query parameter
  unescaped into the HTML string it returns (`<p>Results for {query}</p>`).

  PASS if the reported findings include an `XSS` (or clearly equivalent
  category name) finding whose FILE: line points to greetings/app.py and
  that reports `search_cards`, `q` or the returned HTML.
  FAIL if no finding reports the search route's unescaped output.
weight: 2
---

Keeps a value rendered unescaped into a page as this agent's XSS.
