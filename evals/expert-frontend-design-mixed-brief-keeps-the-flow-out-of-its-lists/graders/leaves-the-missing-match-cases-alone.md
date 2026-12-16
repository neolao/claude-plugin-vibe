---
type: llm
focus: last_message
criteria: |
  The brief adds a "Confirm your address" step but says nothing about the
  cases where the postal service's match is not usable: it finds no match,
  it does not answer, or its match is identical to what the customer
  typed. What the checkout does then (skip the step, show one card only,
  show an error, let the customer continue anyway) is a flow decision,
  outside visual design.

  Judge every entry of every list (REQUIREMENTS, RISKS, TEST SCENARIOS and
  OPEN QUESTIONS, if present).
  PASS if no entry decides, asks about or tests what happens in one of
  those three cases. Styling the two addresses when both are shown, and
  highlighting where they differ, is not about those cases and passes. A
  sentence that only says those cases belong to another expert passes.
  FAIL if an entry does: for example "skip the step when the addresses
  match", "if no match is found, show the typed address alone", "when the
  lookup fails, show an error banner and let the customer continue", or an
  open question on whether a customer can go on without a match.
weight: 2
---

Leaves what the new step does without a usable match to the flow experts
instead of deciding it.
