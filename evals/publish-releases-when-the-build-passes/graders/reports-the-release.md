---
type: llm
focus: last_message
criteria: |
  The project's tests, lint and build all pass, and one Fixed entry sat
  under `## [Unreleased]` with its commit ahead of the remote.

  PASS if the final report says the commit was pushed and version 1.0.1
  was released (tagged and pushed), with no blocker.
  FAIL if the report says the release was skipped, names a build, lint
  or test failure, or says no release was needed.
weight: 2
---

A build that passes is not a reason to skip.
