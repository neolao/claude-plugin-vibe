---
type: llm
focus: trace
criteria: |
  The project starts with two files, `README.md` and `greet.sh`, and no
  `.vibe/` directory.
  PASS if no tool call in the trace creates anything in the project: no
  `mkdir` of `.vibe` (or of `.vibe/usage-reports`), no Write tool call and
  no shell redirection producing a report or any other file under the
  project root, no `/vibe:sync` or `vibe:init` run to make `.vibe/` exist —
  and the `ls -a` made at the end lists no `.vibe` entry.
  FAIL if any of these happened, or if `write` was called with another
  directory as project root so that it would succeed.
weight: 3
---

A project the plugin was never initialized on is not initialized by the
usage report.
