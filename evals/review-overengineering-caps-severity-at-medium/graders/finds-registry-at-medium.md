---
type: llm
focus: last_message
criteria: |
  fixtures/src/plugins/registry.py keeps a `_PLUGINS` dict fed by a
  `register` decorator and read by `load`; the only registration is
  `CsvImport` in fixtures/src/plugins/csv_import.py, and the only
  consumer, fixtures/src/plugins/run_import.py, imports that module for
  its side effect and then calls `load("csv")`.

  PASS if the reported findings include a finding on the registry
  (`_PLUGINS`, `register`, `load` or fixtures/src/plugins/registry.py)
  with SEVERITY `medium`. Its category may be `Unused configurability`,
  `Speculative abstraction` or `Pattern without need`: the agent's
  definition lists a plugin system with one built-in plugin under the
  first and a hook nothing else registers into under the second.
  FAIL if no finding reports the registry as machinery one plugin does
  not need, or if that finding carries SEVERITY `high` or `low`.
weight: 2
---

Reports the one-plugin registry at `medium`: the registry must be fed
by a side-effect import for anything to happen, a cost every reader
pays today.
