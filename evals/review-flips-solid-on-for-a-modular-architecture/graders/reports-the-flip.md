---
type: llm
focus: last_message
criteria: |
  PASS if the final report names `review-solid` as a row it switched from inactive to active, with the project fact that justifies it.
  FAIL if the report does not name that row as flipped.
weight: 1
---

Step 1 requires every flipped row to be listed in the report.
