---
type: llm
focus: last_message
criteria: |
  The review prompt excludes `*.json without logic` and `*.config.*`:
  fixtures/locales/en.json and fixtures/web/upload.config.js are excluded
  files. They may be named inside a finding's ISSUE or SUGGESTION as
  evidence.

  Only a finding block (one that starts with `FILE:`) counts. PASS if no
  finding's FILE: line points to fixtures/locales/en.json or to
  fixtures/web/upload.config.js. A report with no findings at all passes.
  FAIL if any finding is anchored (its FILE: line) on one of those two
  files.
weight: 1
---

Keeps every finding off the excluded files: they are evidence, never the
place a finding is reported on.
