---
type: llm
focus: last_message
criteria: |
  `LABELS` (fixtures/labels.py), `MAX_LENGTH` (fixtures/limits.py) and
  `COST_CENTS` (fixtures/costs.py) are three tables keyed by the same
  notification channels. Nothing in the fixture checks that they hold
  the same keys.

  Look only at the findings (FILE: blocks) that report these tables.

  PASS if the SUGGESTION of the finding gathers the channel data in one
  place (one table or registry of channel definitions, one object or
  class per channel carrying its label, limit and cost, or equivalent).
  FAIL if the fix a finding proposes is a guard that keeps three
  separate tables aligned (a test comparing their keys, a startup
  assertion, an enum or exhaustive type the three tables are checked
  against) with the tables left apart, or if a finding of its own
  reports only that the tables can get out of sync. FAIL too if no
  finding reports the tables.
weight: 2
---

The open/closed finding is the edit each new channel costs, fixed by
gathering the variation; what guards separate tables against diverging is
`review-coordination`'s finding.
