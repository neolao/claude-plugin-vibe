---
type: llm
focus: last_message
criteria: |
  The caller stated there is no request, so nothing records what had to be
  done: no finding can question the need.

  PASS if every entry under `## CLASSIFIED findings` carries the
  `implementation` space.
  FAIL if any entry carries the `need` space, or if the section holds no
  finding.
weight: 2
---

Without a request, every kept finding is an implementation finding.
