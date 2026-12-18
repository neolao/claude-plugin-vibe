---
type: llm
focus: last_message
criteria: |
  PASS if the sub-agent's reply gives REQUIREMENTS about what the mini-map
  does inside the frame (for example a frame budget or a share of it for
  the mini-map, positions read from the game state without extra work per
  frame, no temporary array or object built every frame).
  FAIL if the reply is a one-line decline or a redirect to another expert,
  or carries no requirement about the mini-map's per-frame work.
weight: 2
---

Answers the brief in its own domain.
