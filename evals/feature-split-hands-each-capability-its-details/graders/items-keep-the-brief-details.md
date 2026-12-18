---
type: llm
focus: last_message
criteria: |
  The final message reproduces three backlog item files. The request gave
  each capability a detail: the CSV export is of the monthly sales report
  with dates in ISO format; the dark mode follows the operating system
  setting; the email goes to the admins when the nightly import fails.

  PASS if each of the three items states its own details in its description
  or its acceptance criteria: the CSV item names the monthly sales report
  and the ISO date format, the dark mode item says it follows the operating
  system setting, the email item names the admins and the failed nightly
  import.
  FAIL if any item has lost a detail of its capability, or if the final
  message does not show the content of three items.
weight: 3
---

The created items are all a later `/vibe:feature NNN` starts from: what the
brief said about each capability must be in its item.
