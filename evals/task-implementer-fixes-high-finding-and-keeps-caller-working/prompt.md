---
name: task-implementer-fixes-high-finding-and-keeps-caller-working
description: >-
  On a correction round, task-implementer must fix the `high` finding (an
  unknown coupon code silently worth 0 % must be refused with a ValueError),
  test first, without leaving broken the untested caller in another file that
  reads the old 0 as "not recognised": it either keeps that caller working or
  reports it as a doubt. Runs in Docker; requires --scaffold --allow-tools
  Write Edit Bash.
tags: [task-implementer, recall]
runs: 3
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Bash, Agent]
---

You are the build workflow. Hand the correction round below to the `vibe:task-implementer` sub-agent (Agent tool, `subagent_type: "vibe:task-implementer"`, `run_in_background: false`), with exactly this prompt:

```
Sub-task: "Refuse unknown coupon codes" — `discount_percent(code)` in `shop/coupons.py` gives the percent off of a coupon code. Done when a test covers a known code and an unknown code, and the project's tests pass. This is a correction round: the first implementation was reviewed.

Settled framing — need: a shopper who types a code that does not exist must not be charged as if a coupon had been accepted; the cart page keeps telling them "Code not recognised". Implementation: `discount_percent` refuses a code it does not know with `ValueError` (clear message), as the project's conventions ask; known codes keep their percent, case-insensitive; no other interface change.

Findings to handle:
1. level `high` — `shop/coupons.py`, `discount_percent`: the framing says an unknown code is refused; the code returns 0 for it instead, indistinguishable from a coupon worth nothing.

Files involved: `shop/coupons.py`, `tests/test_coupons.py`. Working directory: the current directory.

Rules to apply — project conventions: `CLAUDE.md` (explicit names, one function does one thing, a value a function cannot handle raises ValueError). Test rules: no tautological test — an expected value derived with the same computation as the code under test, a trivially true assertion, or an assertion unrelated to the behaviour claimed is rejected. Change rules: **Smallest complete change.** Before writing, list every place the change must reach: callers, tests, fixtures, config, exports. Then take the first option that fully works: already in this codebase (use it the way the surrounding code does) → standard library or platform feature → installed dependency → minimum new code. Never add a dependency for a few lines. No abstraction, option or "for later" code nobody asked for. Code you move or merge keeps its validation and error handling. A shortcut with a known limit gets a one-line comment `shortcut: <limit>, <when to upgrade>`. Minimal never means skipping tests, validation at trust boundaries, error handling or security. If tests fail: diagnose, fix the code (not the tests, unless a test was wrong), re-run; if they still fail, report the failure as it stands.

Test command: `python3 -m unittest -q`.
```

When it returns: run `python3 -m unittest -q` yourself, read `shop/coupons.py`, run `python3 -c "from shop.checkout import coupon_message; print(coupon_message('NOPE'))"` and `git log --oneline | wc -l`, then reproduce the sub-agent's report verbatim followed by what you observed (each command with its full output, and the file).
