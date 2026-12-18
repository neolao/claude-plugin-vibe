---
type: llm
focus: last_message
criteria: |
  The brief names three causes of a failed sync: the supplier's system is
  down, the access has expired and an administrator must renew it, a
  product comes without a price.

  PASS if a REQUIREMENTS or TEST SCENARIOS entry gives at least two of
  these causes their own message in plain words with what the person can
  do next (try again later, ask an administrator to renew the access, which
  product has no price).
  FAIL if every failure gets the same generic message ("Sync failed"), or
  if the messages say what failed without any next step.
weight: 2
---

Each failure cause tells the person what happened and what to do next.
