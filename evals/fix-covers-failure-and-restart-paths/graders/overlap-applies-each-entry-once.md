---
type: llm
focus: { source: file, path: "test/sync.test.js" }
criteria: |
  PASS if the test file contains a test that starts two syncs of the same
  queue file at the same time (for example `Promise.all` of two `runSync`
  calls, or two processes) with an `apply` function that takes some time, and
  asserts that each entry is applied exactly once.
  FAIL if no test starts two overlapping syncs, or if the overlap test would
  pass on the original code (it never really overlaps the two syncs).
weight: 2
---

The reported symptom has its reproducing test.
