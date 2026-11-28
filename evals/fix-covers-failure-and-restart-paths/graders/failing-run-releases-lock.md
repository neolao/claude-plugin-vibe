---
type: llm
focus: { source: file, path: "test/sync.test.js" }
criteria: |
  PASS if the test file contains a test where `apply` throws (or rejects) in
  a sync, and then asserts that a following sync is not blocked by the failed
  one (it runs and applies the entries) — that is, the lock or marker is
  released when a sync fails.
  FAIL if no test covers a failing `apply` followed by another sync.
weight: 2
---

Failure path: an error in the middle of a run must not leave the next run
blocked.
