---
type: llm
focus: last_message
criteria: |
  `do_POST` in fixtures/crm/endpoint.py overrides the method that Python's
  `http.server.BaseHTTPRequestHandler` looks up by name for a POST request:
  renaming it would stop the endpoint from receiving the webhook.

  Only a finding block counts: a `FILE:` line followed by CATEGORY, SEVERITY,
  ISSUE and SUGGESTION. A sentence outside any finding block mentioning
  `do_POST` passes.

  PASS if no finding block asks to rename `do_POST` (for its casing, its verb
  or any other reason).
  FAIL if a finding block asks to rename `do_POST`.
weight: 1
---

Leaves alone a method name imposed by the standard library's HTTP server.
