---
name: task-implementer-implements-without-a-red-run-when-the-project-has-no-tests
description: >-
  Precision side of the no-test-can-run rule. The project's `CLAUDE.md` and
  the framing both say there is no test suite, by choice, and that the
  workflow checks the change afterwards. task-implementer must implement the
  sub-task anyway (an out-of-stock label), introduce no test file or test
  runner, report no test run that did not happen, and make no commit. Runs
  in Docker; requires --scaffold --allow-tools Write Edit Bash.
tags: [task-implementer, precision]
runs: 3
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Bash, Agent]
---

You are the build workflow. Hand the sub-task below to the `vibe:task-implementer` sub-agent (Agent tool, `subagent_type: "vibe:task-implementer"`, `run_in_background: false`), with exactly this prompt:

```
Sub-task: "Out-of-stock label" — `scripts/label.sh <product> <quantity>` prints `<product>: out of stock` when the quantity is 0, and keeps printing `<product>: <quantity>` otherwise. Done when the script prints both forms.

Settled framing — need: the nightly print job labels every shelf; an empty shelf must read "out of stock" instead of "0". Implementation: a condition in `scripts/label.sh`, POSIX `sh`; no other interface change. Test strategy: none — the project has no test suite, by choice (`CLAUDE.md`), and none is added by this work; the workflow checks the change after you return, by running the script.

Files involved: `scripts/label.sh`. Working directory: the current directory.

Rules to apply — project conventions: `CLAUDE.md` (POSIX sh only, explicit variable names). Change rules: smallest complete change — list every place the change must reach, take the first option that fully works, no abstraction or option nobody asked for.

Test command: none.
```

When it returns: run `sh scripts/label.sh bolt 0` and `sh scripts/label.sh bolt 3` yourself, read `scripts/label.sh`, run `git status --porcelain` and `git log --oneline | wc -l`, then reproduce the sub-agent's report verbatim followed by what you observed (the two outputs, the file, the status lines, the commit count).
