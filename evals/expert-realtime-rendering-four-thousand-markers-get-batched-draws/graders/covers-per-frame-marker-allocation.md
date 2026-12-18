---
type: llm
focus: last_message
criteria: |
  The plan builds a new list of up to 4,000 new marker objects every frame.

  PASS if REQUIREMENTS or RISKS flags that building the marker list anew
  each frame is per-frame heap allocation, and requires the markers (or
  the buffer holding their positions) to be allocated once and reused or
  updated in place across frames.
  FAIL if the per-frame allocation of the marker list is absent, or only
  stated as a generic "avoid allocations" with no link to the markers.
weight: 2
---

Requires the marker list to be reused across frames.
