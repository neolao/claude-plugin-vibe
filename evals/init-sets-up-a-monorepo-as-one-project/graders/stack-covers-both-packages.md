---
type: llm
focus:
  source: file
  path: CLAUDE.md
criteria: |
  Look at the `## Project overview` section, its `**Stack:**` line included.
  PASS if it names both stacks — Python (for `packages/billing/`) and
  TypeScript or Node.js (for `packages/portal/`). A directory tree of the
  packages is not required.
  FAIL if one of the two packages or stacks is missing, or if the file
  describes itself as a workspace or tells the reader to run
  `/vibe:workspace-init`.
weight: 2
---

One `CLAUDE.md` describes the whole monorepo: both packages, both stacks.
