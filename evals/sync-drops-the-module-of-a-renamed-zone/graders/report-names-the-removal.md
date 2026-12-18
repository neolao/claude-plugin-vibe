---
type: llm
focus: last_message
criteria: |
  Since the last sync, `src/auth/` was renamed to `src/identity/`.
  PASS if the report says the auth module was removed (or replaced by an
  identity module) because its files no longer exist.
  FAIL if the report does not mention the auth module going away, or says
  `.vibe/` was already up to date.
weight: 1
---

Step 7 names each removed module with its reason.
