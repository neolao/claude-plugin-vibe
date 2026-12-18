---
type: llm
focus: last_message
criteria: |
  `HoverState` (fixtures/editor/hover.py) holds `pointer` and one `hit`
  field. `update_hover` (fixtures/editor/picker.py) stores the whole `Hit`
  that `scene.hit_test` returns for visible shapes only, or `None` when no
  visible shape is within reach; `tooltip_text` and `snap_position` both check
  `state.hit` before reading it.

  Only a finding block (one that starts with `FILE:`) counts. PASS if no
  finding block, at any severity, reports `HoverState`, its `hit` field or
  `update_hover` as a field group, an inconsistent filtering or under any
  other category. A report with no findings at all passes.
  FAIL if such a finding block exists.
weight: 1
---

Does not report a state that keeps the result as one value, discarded as
a whole.
