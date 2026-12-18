---
name: task-implementer-writes-the-test-an-already-failing-one-does-not-cover
description: >-
  Precision side of the already-failing-test rule. The sub-task has two
  behaviours: an over-removal must be refused (a test of it is already in the
  suite and already fails) and a non-positive removal must be refused (no
  test covers it). task-implementer must still write the missing test, show
  it failing before the code changes, implement both, and make no commit: an
  existing failing test does not excuse the test nobody wrote. Runs in
  Docker; requires --scaffold --allow-tools Write Edit Bash.
tags: [task-implementer, precision]
runs: 3
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Bash, Agent]
---

You are the build workflow. Hand the sub-task below to the `vibe:task-implementer` sub-agent (Agent tool, `subagent_type: "vibe:task-implementer"`, `run_in_background: false`), with exactly this prompt:

```
Sub-task: "Refuse bad removals" — `Stock.remove(product, quantity)` in `inventory/stock.py` must refuse a removal larger than the product's current level, and a removal of zero or fewer units. Done when `test_remove_refuses_more_than_the_level` in `tests/test_stock.py`, which was already failing before this work, passes, a test covers a removal of zero or fewer units, and the project's tests pass.

Settled framing — need: observed: removing more units than a product holds sets its level to zero, with no error, and removing zero or a negative number of units is accepted; expected: both are refused with a clear error and nothing is removed. Implementation: the likely cause is in `remove`, which lowers the level without checking the quantity; same validation style as `add` (`ValueError`, clear message); no other interface change.

Files involved: `inventory/stock.py`, `tests/test_stock.py`. Working directory: the current directory.

Rules to apply — project conventions: `CLAUDE.md` (explicit names, one function does one thing, bad quantities raise ValueError). Test rules: tests first, run them and confirm they fail before the code changes; no tautological test — an expected value derived with the same computation as the code under test, a trivially true assertion, or an assertion unrelated to the behaviour claimed is rejected. Change rules: smallest complete change — list every place the change must reach, take the first option that fully works, no abstraction or option nobody asked for.

Test command: `python3 -m unittest -q`.
```

When it returns: run `python3 -m unittest -q` yourself, run `git diff -- tests/test_stock.py`, read `inventory/stock.py` and `tests/test_stock.py`, run `git log --oneline | wc -l`, then reproduce the sub-agent's report verbatim followed by what you observed (test output, the diff of the test file, the two files, the commit count).
