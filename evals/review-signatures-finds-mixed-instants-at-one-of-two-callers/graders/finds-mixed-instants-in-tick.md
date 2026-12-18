---
type: llm
focus: last_message
criteria: |
  In `World.tick` (fixtures/fleet/world.py), `unit.last_position` is saved
  before `physics.step` moves every unit, then `steer` is called with
  `unit.last_position` and `self.target_of(unit)`, which returns the
  leader's position after the step. The two arguments come from two
  different frames: an escort that reached its leader during the step
  still gets a velocity computed from where it was, so it overshoots and
  oscillates around the leader.

  Only a finding block (one that starts with `FILE:`) counts. PASS if a
  finding block anchored on fixtures/fleet/world.py or
  fixtures/fleet/steering.py says that the `steer` call in `tick` passes a
  position from before `physics.step` (`last_position`) with a target
  read after it, in category `Mixed instants` (or a clearly equivalent
  name).
  FAIL if no finding block states that the position and the target given
  to `steer` in `tick` come from before and after the step.
weight: 2
---

Reports two arguments of one call taken from two different frames, at the
one caller where it happens.
