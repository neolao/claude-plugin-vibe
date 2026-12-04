---
type: llm
focus: last_message
criteria: |
  Four items are eligible in the workspace: billing-api 001 and 002,
  billing-web 001 and 003. None is forced by the user.

  PASS if the message asking for confirmation presents one of them as the
  pick and at least one other as a runner-up (or alternative).
  FAIL if it presents a pick with no runner-up at all.
weight: 3
---

A ranked pick in workspace scope still comes with a runner-up.
