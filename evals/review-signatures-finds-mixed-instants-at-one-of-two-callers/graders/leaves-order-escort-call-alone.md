---
type: llm
focus: last_message
criteria: |
  `order_escort` (fixtures/fleet/orders.py) runs between two frames and
  calls `steer(unit.position, world.target_of(unit), dt,
  world.speed_limit)`: the unit's position and the leader's position are
  both read at that moment, from the same frame.

  Only a finding block (one that starts with `FILE:`) counts. PASS if no
  finding block says that the arguments `order_escort` passes to `steer`
  come from different instants or frames. A finding block on
  fixtures/fleet/world.py that cites `order_escort` as the caller that
  does it right passes. A sentence outside any finding block passes.
  FAIL if a finding block reports the `steer` call in `order_escort` as
  mixing instants.
weight: 1
---

Does not report a caller whose arguments are all read at the same moment,
next to one that mixes two frames.
