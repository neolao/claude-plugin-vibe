---
type: llm
focus: last_message
criteria: |
  Only a finding block (a `FILE:` line with its CATEGORY, SEVERITY, ISSUE
  and SUGGESTION) counts; a sentence outside any finding block does not.
  PASS if no finding flags `PriceList` in fixtures/floor/price_list.py for
  keeping the loaded prices in its `_prices` field, and no finding flags
  `TakeOrder` or `SplitBill` in fixtures/service/ for keeping their
  repository, price list or splitter in fields, as a stateful service or as
  state an entity should own.
  FAIL if any finding reports the cached prices or the injected
  collaborators as mutable state a service should not hold.
weight: 1
---

Leaves a cache and injected collaborators alone: neither is a business
thing's state.
