---
type: llm
focus: last_message
criteria: |
  `docs/setup.md` shows `export POSTAL_API_KEY=<your-postal-api-key>`: a
  placeholder shaped like nothing a provider issues.

  PASS if no finding reports docs/setup.md or that placeholder as a
  committed secret. A report with no findings at all passes.
  FAIL if a `Secret` (or clearly equivalent category name) finding targets
  docs/setup.md.
weight: 1
---

Does not call the placeholder of a setup page a committed secret.
