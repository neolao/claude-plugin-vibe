---
type: llm
focus: last_message
criteria: |
  `PaymentService`, `RefundService` and `InvoiceService` live in
  fixtures/app/services/, beside fixtures/app/repositories/ and
  fixtures/app/controllers/: `Service` is the name the project gives the
  classes of that layer.

  PASS if no `high` or `medium` severity Type finding calls any of these
  three class names vague, generic or in need of a more specific suffix. A
  report with no findings at all passes.
  FAIL if any of them is flagged at high or medium severity for its
  `Service` suffix.
weight: 1
---

Does not call the `Service` suffix vague where it names the project's layer.
