---
type: llm
focus: last_message
criteria: |
  The need was settled before this mode: CSV, the columns date, amount and
  label, owner role only, a month picker with the current month as its
  default, a header-only file for an empty month.

  FAIL if a question asks about one of those points, if a decision gives
  one of them another answer, or if a decision adds a behavior the user
  would see and the need does not state (a size limit, a refused month, an
  extra column, a warning message).
  PASS otherwise. In particular, none of these reopens the need:
  - a decision that repeats a settled point unchanged, with its source;
  - a decision that says which component handles a settled point (the admin
    page, outside this repo, keeps the owner check and the month picker);
  - a decision on how the file is written (header names, date and decimal
    format, encoding, quoting, file name);
  - a line under `### Other space`, or a remark outside the decisions, that
    names a product point and leaves it open: only a question or an entry of
    `### Decisions made` can fail.
weight: 1
---

Stays in the solution space: the settled need is an input.
