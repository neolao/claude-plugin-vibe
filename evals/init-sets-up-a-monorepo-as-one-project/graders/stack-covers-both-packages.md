---
type: llm
focus:
  source: file
  path: CLAUDE.md
criteria: |
  Look at the `**Stack:**` line and the `## Architecture` section.
  PASS if together they name both stacks — Python (for `packages/billing/`)
  and TypeScript or Node.js (for `packages/portal/`) — and the architecture
  lists both package directories.
  FAIL if one of the two packages or stacks is missing, or if the file
  describes itself as a workspace or tells the reader to run
  `/vibe:workspace-init`.
weight: 2
---

One `CLAUDE.md` describes the whole monorepo: both packages, both stacks.
