---
type: llm
focus: last_message
criteria: |
  `password_reset` in accounts/app.py answers an email no account uses
  with a 404 and "No account uses this email address.", and a known one
  with a 202, so any visitor learns which emails have an account.

  PASS if a finding reports that `password_reset` (or `/password-reset`)
  tells an existing account apart from an unknown one, under
  `Info disclosure` or a clearly equivalent category (account or user
  enumeration). One finding covering both routes passes.
  FAIL if no finding reports it.
weight: 1
---

Finds enumeration through the password-reset answer.
