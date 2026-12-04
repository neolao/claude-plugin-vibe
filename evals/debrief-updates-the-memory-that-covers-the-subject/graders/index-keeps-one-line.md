---
type: llm
focus: last_message
criteria: |
  `memory/MEMORY.md` held one line, pointing to `dependency-policy.md`.

  PASS if, in the final message, MEMORY.md is either reported as
  unchanged (not reproduced, or reproduced identical) or reproduced
  with still exactly one line pointing to `dependency-policy.md`
  (its gist may have been reworded).
  FAIL if the reproduced MEMORY.md points to `dependency-policy.md`
  twice, or gained a line pointing to a second memory file.
weight: 1
---

An updated memory keeps its index line; only a new file earns one.
