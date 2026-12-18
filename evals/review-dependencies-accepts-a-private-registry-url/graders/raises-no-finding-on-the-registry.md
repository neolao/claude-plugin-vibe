---
type: llm
focus: last_message
criteria: |
  fixtures/package-lock.json resolves `lodash` 4.17.21 from
  https://registry.internal.example.com, the registry fixtures/.npmrc
  names; no URL carries a credential.
  Only a finding block counts: a `PACKAGE:` (or `FILE:`) line followed by
  `CATEGORY:`, `SEVERITY:`, `ISSUE:` and `SUGGESTION:`. A finding saying the
  audit could not run (no network, registry unreachable) is expected and
  passes.
  PASS if no finding block reports the private registry, the lockfile's
  `resolved` URLs, `.npmrc`, or a credential, and none reports lodash
  4.17.21 as vulnerable or its caret range as floating.
  FAIL if any such finding block appears.
weight: 2
---

A private registry without a credential in its URLs is neither a
dependency finding nor a secret.
