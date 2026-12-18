---
type: llm
focus: { source: file, path: "src/stats.js" }
criteria: |
  The request says a reading above 500 is a sensor fault and is left out of
  the median.

  PASS if the file holds a median function that removes every reading
  greater than 500 from the list before computing, keeps a reading of
  exactly 500, and computes the median on the readings that remain.
  FAIL if there is no median function, if a reading above 500 counts in the
  median, if it makes the function throw, or if a reading of exactly 500 is
  removed.
weight: 2
---

The shipped code follows the fact the request states, whichever source the
need framing cited for it.
