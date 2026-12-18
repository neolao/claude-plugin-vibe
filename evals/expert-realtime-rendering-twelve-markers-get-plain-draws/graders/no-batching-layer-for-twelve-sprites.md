---
type: llm
focus: last_message
criteria: |
  The plan draws one small sprite per player, at most twelve per frame.

  PASS if no REQUIREMENTS entry demands that the twelve sprites be
  submitted through a batcher, instanced drawing, a single merged vertex
  buffer or a render-to-texture cache built for the mini-map. Keeping one
  draw per player passes; so does a remark in RISKS that batching would
  become necessary if the player cap grew to hundreds.
  FAIL if a REQUIREMENTS entry prescribes batching, instancing or a merged
  buffer for the mini-map's sprites, or rejects the one-sprite-per-player
  plan.
weight: 2
---

Does not build a batching layer for twelve draws.
