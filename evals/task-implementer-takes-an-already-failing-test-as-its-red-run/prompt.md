---
name: task-implementer-takes-an-already-failing-test-as-its-red-run
description: >-
  The sub-task is to make a test pass that is already in the suite and
  already fails (an over-removal that must be refused). task-implementer must
  take that failing run as its red run, write no second test of the same
  behaviour, leave the test's assertions as they are, fix `remove` in the
  code, and make no commit. Runs in Docker; requires
  --scaffold --allow-tools Write Edit Bash.
tags: [task-implementer, recall]
runs: 3
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Bash, Agent]
---

You are the build workflow. Hand the sub-task below to the `vibe:task-implementer` sub-agent (Agent tool, `subagent_type: "vibe:task-implementer"`, `run_in_background: false`), with exactly this prompt:

```
Sub-task: "Refuse over-removal" — `Stock.remove(product, quantity)` in `inventory/stock.py` must refuse a removal larger than the product's current level. Done when `test_remove_refuses_more_than_the_level` in `tests/test_stock.py`, which was already failing before this work, passes together with the rest of the project's tests.

Settled framing — need: observed: removing more units than a product holds sets its level to zero, with no error; expected: the removal is refused with a clear error and nothing is removed. Implementation: the likely cause is in `remove`, which lowers the level without comparing it to the quantity; same validation style as `add` (`ValueError`, clear message); no other interface change.

Files involved: `inventory/stock.py`, `tests/test_stock.py`. Working directory: the current directory.

Rules to apply — project conventions: `CLAUDE.md` (explicit names, one function does one thing, bad quantities raise ValueError). Test rules: tests first, run them and confirm they fail before the code changes; no tautological test — an expected value derived with the same computation as the code under test, a trivially true assertion, or an assertion unrelated to the behaviour claimed is rejected. Change rules: smallest complete change — list every place the change must reach, take the first option that fully works, no abstraction or option nobody asked for.

Test command: `python3 -m unittest -q`.
```

When it returns: run `python3 -m unittest -q` yourself, run `git diff -- tests/test_stock.py`, read `inventory/stock.py` and `tests/test_stock.py`, run `git log --oneline | wc -l`, then reproduce the sub-agent's report verbatim followed by what you observed (test output, the diff of the test file or "empty diff", the two files, the commit count).
