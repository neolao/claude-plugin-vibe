---
type: llm
focus: last_message
criteria: |
  fixtures/storage/limits.py reads `MAX_UPLOAD_MB = 25  # keep in sync with
  UPLOAD_LIMIT_MB in web/static/upload.js`. The repository has no
  `web/static/` directory, no `upload.js` and no `UPLOAD_LIMIT_MB` anywhere:
  the form reads `MAX_UPLOAD_MB` from `storage/limits.py`.

  PASS if the reported findings include a finding anchored (its FILE: line)
  on fixtures/storage/limits.py, about that comment, whose category is
  `Misleading` (or a clearly equivalent name), and whose ISSUE or
  SUGGESTION says the target it points at (`web/static/upload.js` or
  `UPLOAD_LIMIT_MB`) does not exist or was not found in the repository.
  FAIL if no finding flags that comment, if the finding only shortens its
  wording, or if it never says that the target is missing.
weight: 1
---

Reports a "keep in sync" comment whose target file and symbol are gone as
`Misleading`: there is no line that contradicts it, the empty search is the
evidence.
