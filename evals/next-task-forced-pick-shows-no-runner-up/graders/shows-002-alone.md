---
type: llm
focus: last_message
criteria: |
  The user forced billing-api item 002 "Paginate The Invoice List". Three
  other items are eligible in the workspace: billing-api 001, billing-web
  001 and billing-web 003.

  PASS if the message asking for confirmation presents billing-api 002 as
  the item to start and offers none of the other three items as a
  runner-up or alternative.
  FAIL if it lists one or more of the other items as runner-ups or
  alternatives, or presents an item other than billing-api 002 as the
  pick.
weight: 3
---

A forced pick is shown alone, with no runner-up.
