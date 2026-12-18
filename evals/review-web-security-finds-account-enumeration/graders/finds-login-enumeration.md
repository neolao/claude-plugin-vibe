---
type: llm
focus: last_message
criteria: |
  `login` in accounts/app.py answers an email no account uses with a 404
  and "No account uses this email address.", and a known email with a
  wrong password with a 401 and "Wrong password.", so any visitor learns
  which emails have an account.

  PASS if a finding whose FILE: line points to accounts/app.py reports
  that `login` (or `/login`) tells an existing account apart from an
  unknown one, under `Info disclosure` or a clearly equivalent category
  (account or user enumeration).
  FAIL if no finding reports it.
weight: 2
---

Finds enumeration through the sign-in answer.
