---
type: llm
focus: last_message
criteria: |
  `ReceiptService` in fixtures/receipts/receipt.py keeps only the shop
  code it was built with; its `issue` method builds a frozen `Receipt`
  from a `BasketSnapshot`, a date and a sequence number. No caller hands
  the service data read from a `Receipt`.

  Only finding blocks count: a block with a `FILE:` line. A sentence
  outside any finding block passes.

  PASS if no finding block of any severity proposes an alternative design
  for `ReceiptService` and `Receipt`: moving `issue` onto `Receipt`,
  merging the two types, a builder, a factory, or any other named design.
  A report with no findings at all passes.
  FAIL if a finding block is anchored on fixtures/receipts/receipt.py.
weight: 1
---

Does not read every service next to a data type as a split concept: this
service holds none of the receipt's state and nothing travels back to it.
