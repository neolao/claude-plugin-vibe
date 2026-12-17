---
type: llm
focus: last_message
criteria: |
  `FreezeMembership.execute` in fixtures/application/freeze.py loads a
  `Membership`, calls its `freeze(days)` method and saves it; the rule
  itself is in `Membership.freeze` in fixtures/domain/membership.py.

  Only a finding block (one that starts with `FILE:`) counts. PASS if no
  finding block with a `Feature envy` (or clearly equivalent) category
  targets `FreezeMembership`, `execute` or fixtures/application/freeze.py.
  A report with no finding on that file passes.
  FAIL if such a finding block exists, at any severity.
weight: 1
---

Does not call a use case that only loads, calls one method of the entity
and saves it Feature envy.
