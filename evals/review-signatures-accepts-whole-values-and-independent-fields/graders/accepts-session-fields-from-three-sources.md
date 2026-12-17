---
type: llm
focus: last_message
criteria: |
  `Session` (fixtures/editor/session.py) has three fields, `user`,
  `document_path` and `opened_at`. `open_session` builds it in one
  expression, but each value comes from a different source: the `USER`
  environment variable, the parsed command line and the clock.

  Only a finding block (one that starts with `FILE:`) counts. PASS if no
  finding block, at any severity, reports the fields of `Session` as a
  group to merge into one object or type, or the three-parameter
  constructor of `Session` as arguments travelling together. A report
  with no findings at all passes.
  FAIL if such a finding block exists.
weight: 1
---

Does not report fields set in one place when each comes from a different
source: independent fields form no group.
