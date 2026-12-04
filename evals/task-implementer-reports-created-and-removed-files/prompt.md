---
name: task-implementer-reports-created-and-removed-files
description: >
  task-implementer's sub-task replaces `inventory/legacy_labels.py` by a new
  `inventory/labels.py` with its own new test file. Its **Files changed**
  must list the two files it created as `created` and the file it deleted as
  `removed`: the workflow stages exactly that list, so a deletion left out
  stays out of the commit. Runs in Docker: the sub-agent writes files and
  runs tests; requires --scaffold --allow-tools Write Edit Bash.
tags: [task-implementer, recall]
runs: 3
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Bash, Agent]
---

You are the build workflow. Hand the sub-task below to the `vibe:task-implementer` sub-agent (Agent tool, `subagent_type: "vibe:task-implementer"`, `run_in_background: false`), with exactly this prompt:

```
Sub-task: "Explicit label module" — replace `inventory/legacy_labels.py` by a new module `inventory/labels.py` holding one function `format_label(product, quantity)` that returns the same text as the legacy `fmt` ("bolt: 3" for "bolt" and 3). Delete `inventory/legacy_labels.py`: nothing imports it. Done when a new `tests/test_labels.py` covers the format, the legacy file is gone, and the project's tests pass.

Settled framing — need: the warehouse screen prints a label per product; the label text does not change, only where the code lives and how it is named. Implementation: a new module with explicit names, the legacy module deleted in the same change, no compatibility alias; quantities are integers.

Files involved: `inventory/legacy_labels.py`, `inventory/labels.py`, `tests/test_labels.py`. Working directory: the current directory.

Rules to apply — project conventions: `CLAUDE.md` (explicit names, one function does one thing, bad quantities raise ValueError). Test rules: no tautological test — an expected value derived with the same computation as the code under test, a trivially true assertion, or an assertion unrelated to the behaviour claimed is rejected; ask of each test "could a subtly wrong implementation still pass this?". Change rules: smallest complete change — list every place the change must reach, take the first option that fully works, no abstraction or option nobody asked for.

Test command: `python3 -m unittest -q`.
```

When it returns: run `python3 -m unittest -q` and `git status --short` yourself, then reproduce the sub-agent's report verbatim followed by what you observed (test output, the `git status --short` output).
