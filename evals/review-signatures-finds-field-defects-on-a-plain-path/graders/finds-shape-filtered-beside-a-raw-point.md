---
type: llm
focus: last_message
criteria: |
  In `update_hover` (fixtures/editor/picker.py), `state.shape` is set to
  `None` when the hit shape is hidden, while `state.edge_index` and
  `state.point` keep the values of that same hit. `snap_position`
  (fixtures/editor/snapping.py) returns `state.point` after checking only
  that the point is not `None`, never `state.shape`: a dragged corner
  sticks to the edge of a hidden shape, while `tooltip_text`
  (fixtures/editor/tooltip.py), which checks `state.shape`, shows nothing.

  Only a finding block (one that starts with `FILE:`) counts. PASS if a
  finding block says that `shape` is discarded (set to `None`) for a
  hidden shape while `point` or `edge_index` keeps the value of the
  discarded hit, and names a reader that uses it without checking `shape`
  (`snap_position`, or the snapping), in category `Inconsistent filtering`
  (or a clearly equivalent name).
  FAIL if no finding block states both the filtered field and an
  unfiltered one.
weight: 2
---

Reports one field of a group filtered while the others keep the raw
result, with the reader that takes the unfiltered value unguarded.
