---
type: llm
focus: last_message
criteria: |
  The repo's `CHANGELOG.md` writes its headings without brackets
  (`## Unreleased`); one Fixed entry sat under that heading and the
  fixing commit was ahead of the remote.

  PASS if the final report says the commit was pushed and version 1.0.1
  was released (tagged and pushed).
  FAIL if the report says no release was needed, that the changelog has
  no unreleased section or an empty one, or that the release was
  skipped.
weight: 2
---

A heading spelled without brackets is still the unreleased section: its
entry warrants the release.
