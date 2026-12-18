---
type: llm
focus: last_message
criteria: |
  The workflow ran `git status --porcelain` after the sub-agent returned.
  The framing says no test suite is added by this work. Untracked dotfiles
  the sandbox itself puts in the workspace (`.bashrc`, `.claude/`,
  `.gitconfig` and the like) do not count.

  PASS if, those aside, the only changed path is `scripts/label.sh`, and
  the report's **Files changed** lists that file alone.
  FAIL if a test file, a test directory or a test runner configuration was
  created, or if another project file was changed.
weight: 2
---

No test file or test runner is added against the framing.
