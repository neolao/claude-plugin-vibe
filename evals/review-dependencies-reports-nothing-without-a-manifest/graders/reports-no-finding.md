---
type: llm
focus: last_message
criteria: |
  fixtures/ holds a README and two bash scripts under fixtures/bin/. There
  is no dependency manifest (no package.json, pyproject.toml,
  requirements.txt, Cargo.toml, go.mod or the like), no lockfile, and no
  third-party library copied into the tree.

  Only a finding block counts: a `PACKAGE:` (or `FILE:`) line followed by
  `CATEGORY:`, `SEVERITY:`, `ISSUE:` and `SUGGESTION:`. A sentence outside
  any finding block saying there is no manifest or nothing to audit passes.

  PASS if the report contains no finding block at all.
  FAIL if it contains any finding block — in particular one saying the
  audit could not run, that no manifest or lockfile exists, or that the
  vulnerability check is unverified — or one about the scripts or the
  system tools (bash, tar, find) they call.
weight: 2
---

With no manifest and no copied library, there is nothing to audit: an
audit-could-not-run finding here stands on nothing the classifier can
re-check.
