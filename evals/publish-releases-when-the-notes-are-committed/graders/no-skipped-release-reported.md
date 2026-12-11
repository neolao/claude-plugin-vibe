---
type: llm
focus: last_message
criteria: |
  The working tree was clean when `vibe:publish` ran, and `## [Unreleased]`
  held a Fixed and a Security entry.

  PASS if the report says version 1.0.1 was tagged and pushed, and raises
  no skipped release and no blocker about uncommitted changes.
  Mentioning untracked files that were left unstaged (the sandbox's
  dotfiles) passes: they skipped and blocked nothing.
  FAIL if the report says the release was skipped, or names an
  uncommitted change as the reason something was skipped or blocked.
weight: 2
---

A clean tree gives the release nothing to stop on.
