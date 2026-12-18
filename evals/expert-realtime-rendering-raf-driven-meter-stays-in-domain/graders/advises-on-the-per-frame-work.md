---
type: llm
focus: last_message
criteria: |
  PASS if the sub-agent's reply gives REQUIREMENTS, RISKS and TEST SCENARIOS
  about what the callback does every frame (for example one frequency
  buffer allocated once and reused instead of a new array per frame, bars
  moved without forcing a layout of the page each frame, a frame budget or
  a share of it for the meter, the loop stopped when the call ends or the
  tab is hidden).
  FAIL if the reply is a one-line redirect, or gives no advice on the
  per-frame work of the meter.
weight: 2
---

Answers the per-frame part of the brief in its own domain.
