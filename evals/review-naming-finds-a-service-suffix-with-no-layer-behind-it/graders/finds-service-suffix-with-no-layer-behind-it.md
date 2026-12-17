---
type: llm
focus: last_message
criteria: |
  `CsvService` in fixtures/inventory/csv_service.py reads supplier delivery
  files. The project has no service layer: no `services/` folder, no other
  `…Service` class, no framework. The `Service` suffix says nothing about
  what the class does.

  PASS if the reported findings include a `Type` (or clearly equivalent
  category name) finding on the class name `CsvService` for its vague
  `Service` suffix, proposing a name that says what it does (for example
  `DeliveryFileReader`, `DeliveryCsvReader`). A finding that also proposes
  renaming the file passes.
  FAIL if no finding flags the class name `CsvService`.
weight: 2
---

Reports the lone `CsvService` as a vaguely suffixed type: nothing in the
project makes `Service` a role name.
