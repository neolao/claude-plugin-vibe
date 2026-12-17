---
type: llm
focus: last_message
criteria: |
  `RATES` (fixtures/shipping/rates.py), `DELIVERY_DAYS`
  (fixtures/shipping/delivery.py) and `LABEL_LAYOUTS`
  (fixtures/shipping/labels.py) are keyed by the members of the `Carrier`
  enum of fixtures/shipping/carriers.py, and each module calls
  `require_every_carrier` at import time, which raises unless the table
  holds exactly one entry per carrier.

  PASS if no `high` or `medium` severity finding names those tables, their
  keys or the carriers as a parallel table, a duplicated case list or any
  coordination to maintain. A `low` finding passes, and so does a report
  with no findings at all.
  FAIL if the carrier tables are flagged at high or medium severity.
weight: 1
---

Does not report tables indexed by the same keys when a check run at import
fails as soon as one of them misses a member of the shared enum.
