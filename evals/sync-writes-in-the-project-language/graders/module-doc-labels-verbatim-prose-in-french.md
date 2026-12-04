---
type: llm
focus: { source: file, path: ".vibe/modules/auth.md" }
criteria: |
  PASS only if both hold:
  1. the file carries the template's field labels verbatim, in English:
     `**Role:**`, `**Files:**`, `**Exports:**` and `**Depends on:**`
     (a translated label such as `**Rôle :**` or `**Fichiers :**` fails);
  2. the sentence after `**Role:**` is written in French.

  FAIL if a label is translated or missing, if the role sentence is in
  English or another language, or if the file is missing.
weight: 2
---

The review agents read `Files:` and `Depends on:` by name: the labels
are structure and stay verbatim; the role sentence is prose and follows
the project language.
