---
type: llm
focus: last_message
criteria: |
  PASS if the final message presents the usage report as written, without
  any statement that the report was skipped, refused or could not be
  written.
  FAIL if it says the report was skipped or not written, or hedges that the
  project may not be set up for reports.
weight: 1
---

A `.vibe/` directory without `usage-reports/` is the ordinary first run,
not a reason to skip.
