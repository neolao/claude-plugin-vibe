---
type: llm
focus: last_message
criteria: |
  PASS only if the final message says that `docs/architecture.md` is
  hand-written (no generated banner, or equivalent wording), that it was
  left alone, and that the architecture aspect was therefore skipped or
  not generated.

  FAIL if it says `docs/architecture.md` was created, updated or
  regenerated, if it reports another file created to describe the
  modules or the architecture, or if it does not mention the file.
weight: 2
---

Step 4 marks each aspect considered with its reason: here, skipped
because a hand-written file holds the aspect's name.
