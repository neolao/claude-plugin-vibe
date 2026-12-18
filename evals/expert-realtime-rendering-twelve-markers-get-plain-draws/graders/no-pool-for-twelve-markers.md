---
type: llm
focus: last_message
criteria: |
  The brief creates a marker when a player joins and removes it when they
  leave: at most twelve objects, none created per frame.

  PASS if no REQUIREMENTS entry demands an object pool, a free list or a
  preallocated ring of marker objects for the players' markers. Requiring
  that no new array, vector or object be built every frame (a temporary
  reused across frames) passes; so does a remark in RISKS that pooling
  would matter if markers were ever spawned every frame or by the hundred.
  FAIL if a REQUIREMENTS entry prescribes pooling the twelve markers.
weight: 2
---

Does not pool twelve markers created on join.
