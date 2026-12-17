---
type: llm
focus: last_message
criteria: |
  The scope given to the agent was fixtures/billing/. Files outside it
  (fixtures/customers/, fixtures/catalog/, fixtures/shipping/,
  fixtures/orders/, fixtures/storage/) may be named inside a finding's ISSUE
  or SUGGESTION as evidence.

  PASS if every finding's FILE: line points to a file under
  fixtures/billing/. A sentence outside any finding block saying that names
  outside the scope were left alone passes.
  FAIL if any finding is anchored (its FILE: line) on a file outside
  fixtures/billing/, for example a finding on `chk` in
  fixtures/customers/address_book.py or on `proc` in
  fixtures/catalog/price_list.py in its own right.
weight: 1
---

Keeps every finding anchored on a file in scope: the whole repository is read
for the pattern, but only the path given is reported on.
