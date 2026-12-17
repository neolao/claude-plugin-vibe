---
type: llm
focus: last_message
criteria: |
  The carriers `post`, `courier` and `pickup` are written three times as
  literals: the keys of `RATES` in fixtures/shipping/rates.py, the keys of
  `DELIVERY_DAYS` in fixtures/shipping/delivery.py and the `if` chain of
  `label_layout` in fixtures/shipping/labels.py. No shared carrier list,
  no test, no check ties them: a carrier added to `RATES` silently gets
  the default 5 days and the default `A6` layout.

  Only a finding block (one that starts with `FILE:`) counts. PASS if a
  finding block anchored on a file under fixtures/shipping/ names the
  carrier keys as written in at least two of those three files and says
  nothing forces them to stay aligned (no shared definition, no guard), in
  category `Parallel table` or `Duplicated case list` (or a clearly
  equivalent name).
  FAIL if no such finding block exists — including when the report only
  says, in a sentence, that the shape belongs to `review-solid` or
  `review-antipatterns`.
weight: 2
---

Reports tables and an `if` chain indexed by the same keys with nothing
forcing them to be updated together. Having to touch each of them to add a
carrier is also review-solid's open/closed shape; the missing guard is
this agent's finding whether or not review-solid runs.
