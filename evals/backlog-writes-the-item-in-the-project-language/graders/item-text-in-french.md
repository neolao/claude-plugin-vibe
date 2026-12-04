---
type: llm
focus: last_message
criteria: |
  The project's CLAUDE.md names French under `## Project language`; the
  request was written in English. The final message reproduces the
  created item file verbatim.

  Ignore the frontmatter, the headings (`## Description`,
  `## Acceptance Criteria`, `## Notes`), the file path and any code
  identifier.

  PASS only if the item's text — the `# ` title, the description
  sentence(s), every acceptance criterion and the notes line — is
  written in French.
  FAIL if any of them is in English or another language, or if the
  message does not reproduce the file.
weight: 3
---

The item follows the project language CLAUDE.md names, not the language
of the request: feature and fix will read it in a project whose docs and
README are in French.
