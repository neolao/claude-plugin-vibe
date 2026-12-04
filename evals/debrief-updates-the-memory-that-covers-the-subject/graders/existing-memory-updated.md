---
type: llm
focus: last_message
criteria: |
  The final message reproduces every file created or modified under
  `memory/`. `memory/dependency-policy.md` already said the project
  stays on the standard library; answer 2 adds that pandas is never
  added.

  PASS if the reproduced `memory/dependency-policy.md` now mentions
  pandas (never added, rejected, or that the standard library `csv`
  module was chosen over it), in any wording, with its frontmatter and
  its **Why:** / **How to apply:** labels still in place.
  FAIL if the file is not reproduced as modified, if the new point was
  written to another file instead, or if the message says no memory
  was written.
weight: 2
---

The new point lands in the memory that owns the subject: the next
session reads one file on dependencies, not two.
