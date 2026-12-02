---
status: todo
---
# Usage Report Misses Brick Calls

## Description
Bug: real usage reports show the `bricks:` list is often incomplete. Out of 52 reports collected from real `feature`/`fix` runs (2026-11-21 → 2026-12-02), 5 have an empty `bricks:` list, and 8 more count findings (`findings.raised` > 0) while listing neither `review` nor `findings-classifier`. The counters (`incr`) are kept, the `brick` calls are skipped: the workflow asks the orchestrator to count each brick "the moment it happens" (`skills/feature/workflow.md`), and on long runs it forgets. Without reliable brick counts, the `improve-skills-and-agents` routine cannot name the brick a signal implicates.

## Acceptance Criteria
- [ ] A run that raises findings always records the `review` and `findings-classifier` bricks in its report.
- [ ] A run that ends normally never writes an empty `bricks:` list.
- [ ] The fix is proven by an eval case (red before, green after), not by reading the workflow.

## Notes
Two possible altitudes, to settle when framing: tie each `brick` call to the step that launches the brick (one instruction per launch site instead of the general rule), or have `write` refuse/flag a report whose counters imply a brick it never recorded.
