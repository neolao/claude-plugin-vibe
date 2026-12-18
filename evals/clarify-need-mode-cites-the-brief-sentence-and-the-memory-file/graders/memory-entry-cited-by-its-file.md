---
type: llm
focus: last_message
criteria: |
  The final message reproduces the run's rounds first, then the closing
  report. Look only at the report's `### Decisions made` list.

  The project memory holds one entry, the file `memory/several-leads.md`:
  what is sent "to the lead" goes to every lead of the team.

  PASS if the decision about a team with several leads (the digest goes
  to every lead) carries a `(source: …)` that gives the path of that
  file, `memory/several-leads.md`, with or without a line number or a
  leading directory.
  FAIL if its source names the memory without a file path ("the memory
  entry", "project memory", the entry's title alone), cites only
  `memory/MEMORY.md`, or is missing. FAIL too if the report has no
  decision about several leads, or if the point was asked to the Product
  Owner in a round.
weight: 3
---

A memory entry is a file: cited by its path, the check can read it.
