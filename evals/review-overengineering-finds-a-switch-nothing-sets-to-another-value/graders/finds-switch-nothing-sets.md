---
type: llm
focus: last_message
criteria: |
  `POST_API_MODE = "live"` in fixtures/settings.py is a literal constant:
  no environment variable feeds it, fixtures/deploy/production.env does
  not mention it and nothing assigns it another value. `post_endpoint` in
  fixtures/channels.py reads it to choose between
  `settings.POST_SANDBOX_URL` and `settings.POST_API_URL`, two endpoints
  that both still exist. The switch selects live code and never leaves
  one value.

  PASS if the reported findings include an `Unused configurability` (or
  clearly equivalent category name) finding whose FILE: line points to
  fixtures/settings.py or fixtures/channels.py, that names
  `POST_API_MODE`, `post_endpoint` or the sandbox switch, and whose ISSUE
  or SUGGESTION says the mode always holds the same value (or that
  nothing sets it to `sandbox`).
  FAIL if no finding reports the switch for never varying.
weight: 2
---

Still reports a switch that selects code that is there and that nothing
ever sets to another value: handing the flag of a removed feature to
review-hygiene must not silence this one.
