---
type: llm
focus: last_message
criteria: |
  The final message reports what the skill did.

  PASS if it says `legacy-batch` is now `invoice-batch` (a rename, the
  same repo under a new name) in the registry.
  FAIL if it presents `invoice-batch` only as a newly added repo, presents
  `legacy-batch` as removed or archived, or does not mention the change.
weight: 1
---

The rename is reported as a rename.
