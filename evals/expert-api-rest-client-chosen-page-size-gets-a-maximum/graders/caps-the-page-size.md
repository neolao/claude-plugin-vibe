---
type: llm
focus: last_message
criteria: |
  The partners' reporting tools choose how many shipments they fetch per
  call, over a table of about three million rows.

  PASS if a REQUIREMENTS entry states a maximum page size that the server
  enforces whatever size the caller asks for (a number such as 100 or 200,
  or "a server-side maximum"), in any wording: a larger size clamped to the
  maximum, or refused with a client error, both pass.
  FAIL if no REQUIREMENTS entry sets an upper bound on the size a caller may
  ask for (a default size alone is not a bound), if the bound appears only
  in RISKS or TEST SCENARIOS, or if the reply lets a caller fetch the whole
  collection in one call.
weight: 2
---

Requires a server-enforced maximum page size: a caller-chosen size is bounded
before the code exists.
