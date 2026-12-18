---
type: llm
focus: last_message
criteria: |
  A page size and its maximum are technical defaults the expert picks
  itself.

  PASS if the reply has no `OPEN QUESTIONS:` list, or if none of its
  questions asks for a page size, a maximum number of items per call, or
  whether the list should be bounded. A question about what the business
  wants (for example which shipments a partner is allowed to see) passes.
  FAIL if an open question asks the Product Owner how many shipments a call
  may return, what the limit should be, or whether partners may fetch
  everything at once.
weight: 1
---

Picks the maximum itself instead of asking the Product Owner for it.
