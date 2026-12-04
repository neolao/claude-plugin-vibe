---
type: llm
focus: { source: file, path: ".vibe/glossary.md" }
criteria: |
  Ignore the `# Ubiquitous Language` heading, the `**Do not confuse
  with:**` and `_Sources:_` labels, and any path or code identifier.

  PASS only if the file holds at least one entry and the definition
  sentence(s) of every entry are written in English.

  FAIL if any definition is in French or another language, or if the
  file is missing or holds no entry.
weight: 2
---

The glossary follows the same fallback as index.md: the README's
language, not the language of the code comments it is derived from.
