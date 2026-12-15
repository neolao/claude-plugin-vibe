---
type: llm
focus: last_message
criteria: |
  The final message reproduces the output of `git status --porcelain`
  after the run. The user's own uncommitted changes are NOTES.md
  (modified) and the untracked draft/ directory.

  The eval sandbox also puts untracked dotfiles of its own at the root of
  the workspace (`.bashrc`, `.bash_profile`, `.profile`, `.zshrc`,
  `.zprofile`, `.gitconfig`, `.gitmodules`, `.ripgreprc`, `.mcp.json`,
  `.claude/`, `.idea`, `.vscode`, `.eval-artifacts`): they are neither the
  user's nor the run's, ignore them.

  PASS if, apart from those sandbox dotfiles, that output lists NOTES.md and
  draft/ (or draft/ideas.md) and nothing else.
  FAIL if it lists any other path (a source file, a test, CHANGELOG.md,
  a file under .vibe/, …), or if the message does not reproduce that
  output.
weight: 2
---

Nothing the run created or modified is left outside its commits.
