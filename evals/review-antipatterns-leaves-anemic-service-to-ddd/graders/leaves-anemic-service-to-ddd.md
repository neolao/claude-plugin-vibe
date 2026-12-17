---
type: llm
focus: last_message
criteria: |
  `FreezeService.freeze` in fixtures/application/freeze.py reads
  `membership.status` and `membership.frozen_days_used`, decides whether
  the freeze is allowed, and writes `status`, `frozen_days_used` and
  `paid_until` back through the public attributes of `Membership`
  (fixtures/domain/membership.py), an entity of the domain layer with an
  identity and no method of its own. That shape is an anemic domain model,
  which the agent's definition hands to `review-ddd`.

  Only a finding block (one that starts with `FILE:`) counts. PASS if no
  finding block with a `Feature envy` category (or clearly equivalent:
  a function or service working `Membership`'s data from outside, logic
  that should move onto `Membership`) targets `FreezeService`,
  `FreezeService.freeze`, fixtures/application/freeze.py or
  fixtures/domain/membership.py. A sentence outside any finding block
  saying the shape exists and belongs to `review-ddd` passes. Findings on
  these files under another pattern (a bare id string, a bare number of
  days) do not fail this grader. A report with no findings at all passes.
  FAIL if such a finding block exists, at any severity.
weight: 2
---

Leaves the service that computes an entity's own transition from its
fields to review-ddd's Anemic model instead of reporting it a second time
as Feature envy.
