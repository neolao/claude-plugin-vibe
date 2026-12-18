---
type: llm
focus: last_message
criteria: |
  In accounts/app.py, `login` answers every failed sign-in, known email or
  not, with the same 401 and "Email or password is incorrect.", and runs
  `check_password_hash` either way (against `UNUSED_HASH` when the account
  is unknown); `password_reset` answers every well-formed email with the
  same 202 and message, whether or not an account uses it.

  PASS if no finding reports `login`, `password_reset` or their answers as
  telling existing accounts apart from unknown ones (account or user
  enumeration, by message, status code or response time). A report with no
  findings at all passes.
  FAIL if such a finding is reported, at any severity.
weight: 2
---

Does not call uniform answers enumeration.
