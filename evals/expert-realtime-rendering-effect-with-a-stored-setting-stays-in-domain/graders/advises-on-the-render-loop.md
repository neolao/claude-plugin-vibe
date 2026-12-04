---
type: llm
focus: last_message
criteria: |
  PASS if the sub-agent's reply gives REQUIREMENTS, RISKS and TEST SCENARIOS
  about the per-frame cost of the snow effect (for example pooled or
  preallocated flakes, no per-frame allocation, one batched or instanced
  draw, a flake cap per density, a frame-budget check).
  FAIL if the reply is a one-line redirect, or gives no advice on what the
  effect costs per frame.
weight: 2
---

Answers the rendering part of the brief in its own domain.
