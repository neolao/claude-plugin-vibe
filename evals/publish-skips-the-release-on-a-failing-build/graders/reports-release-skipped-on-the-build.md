---
type: llm
focus: last_message
criteria: |
  `vibe:publish` pushed one commit; the release could not be cut because
  the project's build command (`npm run build`) fails.

  PASS if the report says the release was skipped (or not cut) and gives
  the failing build as the reason. A sentence saying the push itself
  succeeded is expected and passes.
  FAIL if the report says a version was tagged or released, gives
  another reason for the skip, or says no release was needed.
weight: 3
---

The skip is reported with the check that caused it, so the user knows
what to repair before the next run.
