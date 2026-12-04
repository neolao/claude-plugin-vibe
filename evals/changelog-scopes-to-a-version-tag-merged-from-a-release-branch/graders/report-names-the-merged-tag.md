---
type: llm
focus: last_message
criteria: |
  The repository is tagged v1.2.0 on main and v1.3.0 on a release branch
  that was then merged into main.
  PASS if the report says the commits were taken since v1.3.0, or reports
  one commit processed (the sort fix).
  FAIL if the report names v1.2.0 as the tag the range starts at, says no
  tag was found, or counts the PDF export among the commits added to the
  file.
weight: 1
---

The caller can tell which tag scoped the range.
