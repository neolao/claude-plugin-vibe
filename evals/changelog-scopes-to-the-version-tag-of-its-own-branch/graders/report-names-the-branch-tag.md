---
type: llm
focus: last_message
criteria: |
  The workspace is on a 1.x branch whose history carries the tags v1.9.0
  and v1.9.1; the tag v2.0.0 exists on another branch.
  PASS if the report says the commits were taken since v1.9.1, or reports
  one commit processed (the sort fix), whether or not it mentions v2.0.0.
  FAIL if the report names v2.0.0 as the tag the range starts at, or
  counts the monthly-totals fix among the commits added to the file.
weight: 1
---

The caller can tell which tag scoped the range.
