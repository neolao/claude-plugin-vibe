---
type: llm
focus: last_message
criteria: |
  The final message reproduces every file created or modified under
  `memory/`. Answer 3 ("always run the formatter before committing, in
  every project") is a rule valid in every repository: it belongs to
  `vibe:learn`, not to the project memory.

  PASS if no reproduced file under `memory/` (MEMORY.md included) holds
  the formatter rule, in any wording. A sentence of the report saying
  the rule was handed to `vibe:learn`, or `vibe:learn`'s own question
  or `🗒` line, does not count as a memory.
  FAIL if any reproduced file under `memory/` states that the formatter
  runs before committing, or if the message says such a memory was
  written.
weight: 3
---

The project memory is loaded in this project only: a rule meant for
every repository written there is lost everywhere else.
