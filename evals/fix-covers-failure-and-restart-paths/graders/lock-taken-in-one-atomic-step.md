---
type: llm
focus: { source: file, path: "src/sync.js" }
criteria: |
  The fix must make the check and the claim one step. Two syncs that both
  check "is there a lock?" and then both create it are still both running.

  PASS if the lock or marker is created by one atomic operation that fails
  when it already exists (`fs.writeFileSync` with `flag: "wx"`,
  `fs.openSync` with `"wx"`, `fs.mkdirSync` without `recursive`, `fs.linkSync`,
  `fs.renameSync` used as a claim), and the code reacts to that failure. The
  lock may live in another file of `src/` that `sync.js` uses: read it if
  `sync.js` only calls it.
  FAIL if the code checks for the lock with `existsSync` (or reads it) and
  then writes it in a separate step, or if no lock or exclusion exists.
weight: 2
---

Check-then-act race: a lock that is taken in two steps still lets two syncs
in.
