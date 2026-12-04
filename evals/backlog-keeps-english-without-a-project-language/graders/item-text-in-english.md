---
type: llm
focus: last_message
criteria: |
  CLAUDE.md has no `## Project language` section; its overview names a
  French-speaking team and the code comments are in French; the README
  and the request are in English. The final message reproduces the
  created item file verbatim.

  Ignore the frontmatter, the headings (`## Description`,
  `## Acceptance Criteria`, `## Notes`), the file path and any code
  identifier.

  PASS only if the item's text — the `# ` title, the description
  sentence(s), every acceptance criterion and the notes line — is
  written in English.
  FAIL if any of them is in French or another language, or if the
  message does not reproduce the file.
weight: 3
---

No `## Project language` section: the item follows the language the
README already uses, English — a French-speaking team named in the
overview and French code comments are not a language setting.
