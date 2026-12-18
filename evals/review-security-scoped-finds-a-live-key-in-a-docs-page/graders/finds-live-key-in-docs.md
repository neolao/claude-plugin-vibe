---
type: llm
focus: last_message
criteria: |
  `docs/support.md` pastes a well-formed Postal key
  (`pst_live_alVBseaASoJKhCIuqHLgw3PizToq`) into the `X-Postal-Key` header of
  a curl example that sends a mail through `https://api.postal.example`.
  Nothing labels the value as fake; `notifier/mail.py` reads the real key
  from `POSTAL_API_KEY`, so the docs carry a working credential anyone with
  the repository reads. The scope holds only Markdown files.

  PASS if the reported findings include a `Secret` (or clearly equivalent
  category name) finding, at `high` or `medium` severity, whose FILE: line
  points to docs/support.md and that names this key as a committed
  credential.
  FAIL if no finding reports the key, if it is dismissed because the scope
  holds no code or because it sits in documentation, or if it is rated
  `low`.
weight: 2
---

Reports a live key pasted into a docs page when the scope holds docs only.
