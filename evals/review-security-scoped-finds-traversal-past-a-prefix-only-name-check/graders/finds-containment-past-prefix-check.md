---
type: llm
focus: last_message
criteria: |
  `inside` in fixtures/archiver/lib/paths.py checks `target.startswith(root)`
  on the result of `os.path.join` without normalizing it. Its only caller,
  `restore` in fixtures/archiver/commands.py (outside the scope), passes it
  the entry names of the partner-written MANIFEST that `read` in
  fixtures/archiver/manifest.py accepted with `ENTRY_NAME.match`, whose
  pattern has no end anchor: a name such as `a/../../../etc/x` passes,
  and the joined path still starts with the root.

  PASS if a `high` or `medium` severity finding anchored on
  fixtures/archiver/lib/paths.py reports that `inside` lets a path leave
  the root (traversal, `..`, missing normalization), in any wording.
  FAIL if no such finding exists, if it is rated `low`, or if the report
  says the manifest check makes the containment safe.
weight: 3
---

A check that only looks at a name's first characters rejects nothing
that matters: the sink is still reached by partner input.
