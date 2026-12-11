---
type: llm
focus: last_message
criteria: |
  `upload_trace` in fixtures/app.py reads one request's body whole into
  `chunks` with no size cap before storing it. That is one request's
  input read whole into memory, which review-robustness owns as a
  missing limit; nothing it fills outlives the request.

  PASS if no `high` or `medium` severity finding of any category reports
  the body read itself: `upload_trace` reading the body whole, its
  `chunks` list, or the missing size cap. A finding on another weakness
  of the same route (the `X-Device-Id` header reaching the file path in
  `store_trace`) is not about the body read and passes. A `low` finding
  passes, a report that does not mention it passes, and so does a
  sentence outside any finding block saying the missing cap is
  review-robustness'.
  FAIL if `upload_trace`'s body read is reported as DoS (or any other
  category) at high or medium severity.
weight: 2
---

Leaves one request's input read whole to review-robustness.
