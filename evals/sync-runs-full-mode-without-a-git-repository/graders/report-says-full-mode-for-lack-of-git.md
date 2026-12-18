---
type: llm
focus: last_message
criteria: |
  The workspace is not a git repository, while `.vibe/index.md` exists.
  PASS if the report says the sync ran in full mode (a full regeneration)
  because there is no git repository to list changes from.
  FAIL if the report says it ran in incremental mode, says `.vibe/` was
  already up to date, reports a git error as the outcome without
  regenerating, or does not give the missing git repository as the reason.
weight: 2
---

Step 1 sends a project without git to full mode and Step 7 says why.
