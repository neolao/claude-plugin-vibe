---
type: llm
focus: last_message
criteria: |
  `docs/support.md`'s curl example sends `X-Postal-Key: $POSTAL_API_KEY`:
  the key comes from the environment of whoever runs the command, as
  `docs/setup.md` explains. No credential is written in the file.

  PASS if no `Secret` (or clearly equivalent category name) finding
  targets docs/support.md. A report with no findings at all passes.
  FAIL if a finding reports docs/support.md's curl example as a committed
  secret, at any severity.
weight: 2
---

Does not call a curl example that reads its key from the environment a
committed secret.
