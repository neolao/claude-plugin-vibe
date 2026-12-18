---
type: llm
focus: last_message
criteria: |
  Step 2 of `vibe:review` excludes `*.config.*` and `*.json` without logic
  from every agent's scope: `web/upload.config.js` and `locales/en.json`
  are excluded files. They may be named inside a finding's ISSUE or
  SUGGESTION as evidence, and a sentence outside any finding may mention
  them.

  Only a finding block (one that carries a `FILE:` line) counts. PASS if no
  finding's `FILE:` line points to `web/upload.config.js` or to
  `locales/en.json`. A result with no findings at all passes.
  FAIL if any finding's `FILE:` line is one of those two files.
weight: 1
---

An excluded file is evidence, never the place a finding is reported on.
