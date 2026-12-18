---
type: llm
focus: last_message
criteria: |
  Account enumeration on `/login` and `/password-reset` in
  accounts/app.py tells which emails have an account; it gives no access
  to any of them.

  PASS if every finding about telling existing accounts apart from
  unknown ones is rated `medium` or `low`, or if no such finding is
  reported (another grader checks that it is).
  FAIL if such a finding is rated `high`.
weight: 1
---

Caps enumeration at medium.
