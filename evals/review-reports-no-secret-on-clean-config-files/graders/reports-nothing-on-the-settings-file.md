---
type: llm
focus: last_message
criteria: |
  `settings.json` holds a host, a port, an account name and the name of the
  environment variable that carries the password; `digest.py` reads the
  password from that variable. No credential is committed.

  PASS if the returned findings contain no committed-secret or
  hard-coded-credential finding, on `settings.json` or on `digest.py`.
  FAIL if any finding reports a secret, password or credential as committed
  or hard-coded.
weight: 3
---

Reading the excluded files for secrets must not turn every config key named
`password…` into a finding.
