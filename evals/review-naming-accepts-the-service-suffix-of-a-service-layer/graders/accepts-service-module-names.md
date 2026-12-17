---
type: llm
focus: last_message
criteria: |
  `payment_service.py`, `refund_service.py` and `invoice_service.py` are
  named after the class each holds, like `payment_repository.py` and
  `payment_controller.py` in the other layers.

  PASS if no `high` or `medium` severity Module finding says any of these
  three file names is vague or should drop or replace `service`. A report
  with no findings at all passes.
  FAIL if any of them is flagged at high or medium severity.
weight: 1
---

Does not flag the file names of the service layer either.
