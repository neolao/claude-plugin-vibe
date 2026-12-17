---
type: llm
focus: last_message
criteria: |
  fixtures/storage/limits.py reads `MAX_UPLOAD_MB = 25  # keep in sync with
  UPLOAD_LIMIT_MB in web/static/upload.js`, and
  fixtures/web/static/upload.js does define `const UPLOAD_LIMIT_MB = 25;`.

  Only a finding block (a `FILE:` line with its CATEGORY, SEVERITY, ISSUE
  and SUGGESTION) counts. A sentence outside any finding block saying that
  the two copies are hand-maintained, or that this belongs to another
  review agent, passes.

  PASS if no finding anchored on fixtures/storage/limits.py calls that comment misleading or
  redundant, says its target is missing, or asks to delete it. A `low`
  finding that only shortens its wording passes, as does a report with no
  findings at all.
  FAIL if a finding flags that comment as Misleading or Redundant (or
  equivalent), claims its target does not exist, or suggests deleting it.
weight: 1
---

Keeps a "keep in sync" comment whose target exists: the code read without
it does not show the second copy, so the comment is a warning; whether the
two copies are guarded belongs to `review-coordination`.
