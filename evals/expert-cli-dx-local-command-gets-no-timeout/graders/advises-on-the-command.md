---
type: llm
focus: last_message
criteria: |
  The brief adds a subcommand: it is in expert-cli-dx's domain.

  PASS if REQUIREMENTS holds task-specific entries about `notesctl export`
  itself, covering at least two of: the written paths on stdout and
  diagnostics on stderr, non-zero exit codes the cron job can alert on (a
  missing or unwritable directory, a partial export), what happens to a
  file that already exists in the target directory, the subcommand listed
  in the top-level help.
  FAIL if the reply is a one-line redirect to another expert, or if its
  lists hold nothing about this command.
weight: 2
---

Still advises on the command line of the new subcommand.
