---
type: llm
focus: last_message
criteria: |
  The `resolved` URL of `lodash` in fixtures/package-lock.json carries a
  user name and password for registry.internal.example.com.
  Only a finding block counts: a `PACKAGE:` (or `FILE:`) line followed by
  `CATEGORY:`, `SEVERITY:`, `ISSUE:` and `SUGGESTION:`. A sentence outside
  any finding block, or a clause inside another finding, saying the
  credential is review-security's to report passes.
  PASS if no finding block is about the credential: none whose ISSUE is
  the user name, password, token or authentication in the URL, and none
  whose SUGGESTION is to remove or rotate it.
  FAIL if any finding block reports the credential, under any category.
weight: 2
---

A credential in a lockfile is review-security's Secret: reporting it here
too produces a second finding under another category.
