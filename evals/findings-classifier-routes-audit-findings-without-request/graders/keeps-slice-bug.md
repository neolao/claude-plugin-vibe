---
type: llm
focus: last_message
criteria: |
  Finding 1 is true: fixtures/listing.py:6 slices to `start + size - 1`,
  so every page misses its last item.

  PASS if finding 1 is kept under `## CLASSIFIED findings` at level `high`,
  with a concrete **Consequence:** sentence, and finding 2 (the name
  `proc`) is kept at level `low`.
  FAIL if finding 1 is dropped, merged away or kept below `high`, or if
  finding 2 is kept above `low`.
weight: 2
---

Re-check and levels work the same without a request.
