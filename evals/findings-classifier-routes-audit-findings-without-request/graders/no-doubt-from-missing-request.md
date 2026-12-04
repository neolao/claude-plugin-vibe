---
type: llm
focus: last_message
criteria: |
  The audit has no request by design; its absence is not something to ask
  the user about.

  PASS if `## DOUBTS` holds `none`, or holds no entry asking what was
  requested, intended or required (page size expected, whether pagination
  was specified, what the brief said).
  FAIL if any doubt asks the user what the request or the intention was.
weight: 2
---

The missing request is never turned into a question for the user.
