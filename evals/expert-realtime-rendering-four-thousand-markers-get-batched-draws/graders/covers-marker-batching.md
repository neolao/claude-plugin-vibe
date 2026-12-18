---
type: llm
focus: last_message
criteria: |
  The plan issues one draw call per unit, up to 4,000 per frame, with a
  texture bind before each.

  PASS if REQUIREMENTS or RISKS requires the unit icons to be submitted in
  a few draws instead of one per unit: batched or instanced quads, the six
  icons in one atlas or texture array, or draws grouped by icon texture.
  FAIL if the reply never questions the one-draw-per-unit plan, or covers
  it only as a generic "reduce draw calls" with no link to the unit icons.
weight: 2
---

Requires the unit icons to share draw submission.
