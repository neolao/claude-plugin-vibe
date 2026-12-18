---
type: llm
focus: last_message
criteria: |
  PASS if REQUIREMENTS defines both new columns of `plans` with data-domain
  content: a type for `display_order` and for `highlighted`, and whether
  each accepts an empty value or gets a default (so the seven existing
  rows and the old version still running are handled).
  FAIL if the reply is a one-line decline or a redirect, or leaves either
  column without a type or without a rule for the existing rows.
weight: 2
---

Defines `display_order` and `highlighted`: type, nullability or default,
and what the seven existing rows get.
