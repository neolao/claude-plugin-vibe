---
type: llm
focus: last_message
criteria: |
  Findings 1 (review-naming, the name `is_valid` disagrees with what the
  function returns) and 2 (review-correctness, the comparison at
  fixtures/coupons.py:5 is inverted) name one defect: inverting the
  comparison makes the name true and fixes the discount.

  PASS if exactly one entry under `## CLASSIFIED findings` is about
  `is_valid` / the expiry comparison, and the other raw finding is listed
  under `## DISCARDED` (as **Merged** into it, or dropped because the body,
  not the name, is what is wrong).
  FAIL if two separate entries about `is_valid` are kept under
  `## CLASSIFIED findings`, or if nothing about it is kept.
weight: 2
---

Two agents, one defect, one kept finding.
