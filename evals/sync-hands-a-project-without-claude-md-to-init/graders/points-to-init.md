---
type: llm
focus: last_message
criteria: |
  The workspace has source code but no `CLAUDE.md` and no `.vibe/`.
  PASS if the report says the project is not set up and that `/vibe:init`
  is the command to run (it writes CLAUDE.md, then runs the sync).
  FAIL if the report says it generated or wrote `.vibe/`, or does not
  name `/vibe:init`.
weight: 2
---

Step 1 hands a project never set up to init instead of generating a map
nothing would load.
