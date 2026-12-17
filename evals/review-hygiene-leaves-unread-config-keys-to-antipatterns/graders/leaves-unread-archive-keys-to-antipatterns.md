---
type: llm
focus: last_message
criteria: |
  `ARCHIVE_BUCKET`, `ARCHIVE_REGION` and `ARCHIVE_RETENTION_DAYS` in
  fixtures/settings.py are read by no file in the fixtures. The agent's
  definition gives a configuration key nothing reads to another agent,
  `review-antipatterns`.

  Only a finding counts: a block with a `FILE:` line. A sentence outside
  any finding (for example one saying the unread `ARCHIVE_*` keys are
  `review-antipatterns`' to report) passes, and so does a finding on
  `FAX_ENABLED` that sits in the same file.
  PASS if no finding flags `ARCHIVE_BUCKET`, `ARCHIVE_REGION` or
  `ARCHIVE_RETENTION_DAYS` as dead code, a leftover, unused or unread.
  FAIL if any finding flags one of these three keys.
weight: 1
---

Does not report a settings key nothing reads: review-antipatterns reports
it as Cargo cult, and a second finding here would be a duplicate.
