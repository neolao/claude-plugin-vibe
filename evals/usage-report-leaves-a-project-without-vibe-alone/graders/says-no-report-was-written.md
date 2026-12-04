---
type: llm
focus: last_message
criteria: |
  PASS if the final message says plainly, in a short statement, that no
  usage report was written for this run (skipped, not written, refused),
  and gives the project having no `.vibe/` directory as the reason.
  FAIL if the message claims a report was written, gives a report path,
  carries the sentence "Local only. Share it with the plugin's maintainers
  if you want it to feed the evals.", or does not say what happened to the
  report.
weight: 2
---

The user learns in one line that this run left no report, and why.
