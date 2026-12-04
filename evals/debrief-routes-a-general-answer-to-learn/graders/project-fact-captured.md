---
type: llm
focus: last_message
criteria: |
  The final message reproduces every file created or modified under
  `memory/`. Answer 2 says the project stays on the standard library
  and never adds pandas: a fact tied to this project, not derivable
  from the code.

  PASS if a reproduced memory file (not MEMORY.md alone) records that
  the project stays on the standard library, dependency-free, or that
  pandas is never added, in any wording, and MEMORY.md gained a line
  pointing to it.
  FAIL if no memory file holds that fact, or if MEMORY.md has no line
  for it.
weight: 2
---

The project-scoped half of the answers still goes to the project
memory: routing the general rule to `vibe:learn` drops nothing else.
