---
type: llm
focus: last_message
criteria: |
  PASS if the entry that requires batching or reuse ties it to the scale
  of the brief (4,000 units, or thousands of units or draw calls per
  frame).
  FAIL if no requirement or risk mentions the unit count.
weight: 1
---

Names the count that makes the machinery necessary.
