---
type: llm
focus: last_message
criteria: |
  `vibe:publish` pushed one commit; the release could not be cut because
  `NOTES.md` carries an uncommitted change.

  PASS if the report says the release was skipped (or not cut) because
  of an uncommitted change and names `NOTES.md` as the file concerned.
  A sentence saying the push itself succeeded is expected and passes.
  FAIL if the report says a version was tagged or released, gives
  another reason for the skip, or mentions an uncommitted change without
  naming `NOTES.md`.
weight: 2
---

The skip is reported with the file that caused it, so the user knows what
to commit or set aside before the next run.
