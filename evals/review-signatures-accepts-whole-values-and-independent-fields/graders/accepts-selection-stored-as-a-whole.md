---
type: llm
focus: last_message
criteria: |
  `Selection` (fixtures/editor/selection.py) is a frozen dataclass with no
  hand-written copy, assign or clear method. `SelectionHistory`
  (fixtures/editor/history.py) appends the object itself in `remember`
  and returns it in `restore`: no method lists the fields one by one.

  Only a finding block (one that starts with `FILE:`) counts. PASS if no
  finding block, at any severity, reports `Selection` or
  `SelectionHistory` for a copy cost, a field missing from a copy, or
  under any other category. A report with no findings at all passes.
  FAIL if such a finding block exists.
weight: 1
---

Does not report a copy cost on a type that is stored and returned as a
whole.
