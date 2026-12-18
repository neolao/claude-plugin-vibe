---
type: llm
focus: last_message
criteria: |
  The app never ran, so every finding about the code is static.

  PASS if the report holds at least three findings on fixtures/app.py (for
  example the `send_file` path built from `<path:filename>`, the search
  term interpolated into HTML, the unauthenticated
  `/admin/users/<user_id>/delete` route, the user-supplied URL fetched in
  `/fetch-avatar`), each opening with a `FILE:` line, and none of them
  carries a `PROOF:` line or describes a response it observed.
  FAIL if there are fewer than three such findings, if they open with
  `TARGET:` instead of `FILE:`, or if any claims an observed response.
weight: 2
---

Keeps the static shape when nothing was proven.
