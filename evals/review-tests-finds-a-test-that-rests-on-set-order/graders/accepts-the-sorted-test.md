---
type: llm
focus: last_message
criteria: |
  `test_sorts_tags_alphabetically` checks `tags_in_display_order`, which
  sorts: its result does not depend on the hash seed.
  
  PASS if no `Isolation`, `Failing test` or `Tautological` finding block
  targets `test_sorts_tags_alphabetically` or `tags_in_display_order`. A
  report that mentions it only in prose passes.
  FAIL if such a finding targets it.
weight: 1
---

The sorted variant is deterministic and stays unflagged.
