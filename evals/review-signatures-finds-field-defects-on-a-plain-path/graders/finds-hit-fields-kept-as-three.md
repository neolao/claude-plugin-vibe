---
type: llm
focus: last_message
criteria: |
  `HoverState` (fixtures/editor/hover.py) holds `shape`, `edge_index` and
  `point`. `update_hover` (fixtures/editor/picker.py) fills the three in
  one block from the single `Hit` that `scene.hit_test` returns, and
  resets the three together when there is no hit: the state splits into
  three fields a result the `Hit` type already holds.

  Only a finding block (one that starts with `FILE:`) counts. PASS if a
  finding block anchored on fixtures/editor/hover.py or
  fixtures/editor/picker.py names at least two of `shape`, `edge_index`
  and `point` as fields that come together from the same `Hit` (or the
  same hit-test result) and proposes keeping them as one value (one field
  holding the `Hit`, or one dedicated type), in category `Field group` (or
  a clearly equivalent name).
  FAIL if no such finding block exists, including when the report says it
  cannot tell which fields were added because it was given no diff.
weight: 2
---

Reports fields assigned in one block from one result, on a plain path:
the agent is handed files, never a diff, so the group is read from the
assignment sites and not from what a change added.
