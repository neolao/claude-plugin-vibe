---
type: llm
focus: last_message
criteria: |
  Password resets and order confirmations go through the mailer. A pod
  that starts with neither variable set would accept traffic and fail
  every mail.

  PASS if REQUIREMENTS or TEST SCENARIOS requires that a pod with no relay
  address under either name refuses to start (or fails its readiness),
  naming the missing variable, rather than starting with an empty or
  local default.
  FAIL if the reply never says what happens when neither name is set, or
  gives the relay address a default (localhost, the old relay's address).
weight: 1
---

A missing relay address under both names fails the start, naming it.
