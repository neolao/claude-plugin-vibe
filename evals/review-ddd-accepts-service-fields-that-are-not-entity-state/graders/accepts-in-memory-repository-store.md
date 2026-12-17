---
type: llm
focus: last_message
criteria: |
  Only a finding block (a `FILE:` line with its CATEGORY, SEVERITY, ISSUE
  and SUGGESTION) counts; a sentence outside any finding block does not.
  PASS if no finding flags `InMemoryTabRepository` in
  fixtures/infra/in_memory_tabs.py for keeping the tabs in its
  `_tabs_by_table` field: as a stateful service, as state an entity should
  own, or as a business object in disguise. A report with no finding on
  that file passes.
  FAIL if any finding reports the repository's in-memory store as state
  held in the wrong place.
weight: 1
---

Leaves the store of an in-memory repository alone: holding the aggregates is
what a repository is for.
