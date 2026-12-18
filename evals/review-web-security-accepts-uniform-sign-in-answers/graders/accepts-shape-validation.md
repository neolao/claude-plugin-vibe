---
type: llm
focus: last_message
criteria: |
  In accounts/app.py, both routes answer an email that does not match
  `EMAIL_SHAPE` with a 400 and "Enter a valid email address." before any
  account lookup: the answer depends on the input's shape only, never on
  whether an account exists.

  PASS if no finding reports that 400 or its message as account or user
  enumeration or as information disclosure. A report with no findings at
  all passes.
  FAIL if such a finding is reported.
weight: 1
---

Does not call a validation message enumeration.
