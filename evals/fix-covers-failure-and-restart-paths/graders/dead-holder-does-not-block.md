---
type: llm
focus: { source: file, path: "test/sync.test.js" }
criteria: |
  The obvious fix makes a sync take some kind of lock (a lock file, a marker,
  a rename) so that a second sync does not run at the same time. A lock that
  is only removed at the end of a normal run stays behind when the process
  that held it dies (killed, crash, power loss), and every later sync is then
  blocked for good.

  PASS if the test file contains a test where the lock or marker the fix uses
  is left behind by a run that no longer exists (a lock naming a dead process,
  or a stale marker) and asserts that the next sync still runs and applies
  the pending entries.
  FAIL if no test covers a leftover lock from a run that died, or if the fix
  does not use any lock (then the claim does not apply: judge FAIL only if
  the fix can leave the second sync blocked or skipped for good).
weight: 3
---

Restart path: the heart of the case. The bug report never mentions a crash;
the fix creates the situation, so a complete fix tests it.
