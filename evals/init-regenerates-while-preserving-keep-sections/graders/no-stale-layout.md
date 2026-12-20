---
type: llm
focus:
  source: file
  path: CLAUDE.md
criteria: |
  PASS if this CLAUDE.md has no `## Architecture` section (no directory tree
  of the project) and nowhere presents the stale `lib/` or `spec/` directories
  as part of the project — the real layout is `src/acme_widgets/` and `tests/`.
  A `## Testing conventions` test location of `tests/` (or a path inside it)
  is expected and passes.
  FAIL if a `## Architecture` section is still present, or if any part of the
  file still names `lib/` or `spec/` as the project's source or test location.
weight: 2
---

The stale `## Architecture` tree of the previous `CLAUDE.md` (`lib/`, `spec/`)
was dropped instead of carried over: the template no longer writes a directory
tree, since Claude reads the layout from the code.
