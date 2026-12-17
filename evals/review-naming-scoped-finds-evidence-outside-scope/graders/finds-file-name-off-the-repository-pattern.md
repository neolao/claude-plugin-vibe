---
type: llm
focus: last_message
criteria: |
  The multi-word module names of the repository are snake_case:
  `address_book.py`, `price_list.py`, `tracking_events.py`,
  `order_lines.py`. `fixtures/billing/creditNotes.py` is camelCase. The other
  two files of fixtures/billing/ (`invoices.py`, `reminders.py`) are single
  words and show no convention.

  PASS if the reported findings include a `Module` (or clearly equivalent
  category name) finding on the file name `creditNotes.py` saying it breaks
  the snake_case file naming used elsewhere (proposing `credit_notes.py`).
  FAIL if no finding flags the file name `creditNotes.py`.
weight: 1
---

Reports the camelCase `creditNotes.py` against the snake_case module names of
the rest of the repository.
