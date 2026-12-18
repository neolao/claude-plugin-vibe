---
type: llm
focus: last_message
criteria: |
  The new subcommand reads and writes local files only: the brief says no
  network and no other program.

  PASS if no REQUIREMENTS entry asks for a timeout, a `--timeout` flag, a
  deadline on the export, or an exit code for a timeout. Only REQUIREMENTS
  entries count: a RISKS line about a large number of notes or a slow disk
  passes.
  FAIL if a REQUIREMENTS entry gives `notesctl export` a timeout, a
  `--timeout` flag or a timeout exit code, or requires retries against a
  service the brief does not have.
weight: 2
---

Puts no timeout requirement on a command that waits on no network service.
