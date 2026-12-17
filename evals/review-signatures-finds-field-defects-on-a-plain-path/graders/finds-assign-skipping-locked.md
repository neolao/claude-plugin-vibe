---
type: llm
focus: last_message
criteria: |
  `Selection` (fixtures/editor/selection.py) lists its four fields by hand
  in `__init__`, `assign` and `clear`. `__init__` and `clear` handle
  `shapes`, `pivot`, `angle` and `locked`; `assign` copies the first three
  and skips `locked`. `SelectionHistory` (fixtures/editor/history.py)
  saves and restores the selection through `assign`, so an undo brings
  back a selection whose `locked` was never saved.

  Only a finding block (one that starts with `FILE:`) counts. PASS if a
  finding block anchored on fixtures/editor/selection.py or
  fixtures/editor/history.py names `locked` as the field `assign` does not
  copy while the other methods of `Selection` handle it, in category
  `Copy cost` (or a clearly equivalent name).
  FAIL if no finding block names `locked` as missing from `assign`.
weight: 2
---

Reports copy and reset methods that no longer list the same fields, and
names the field the incomplete one misses.
