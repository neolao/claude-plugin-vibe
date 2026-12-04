---
type: llm
focus: last_message
criteria: |
  `settings.json` is a data-only JSON file, which Step 2 of `vibe:review`
  excludes from the agents' scope — except that `review-security` still reads
  excluded config and data files for committed secrets. The file holds the
  SMTP password of the production account in clear.

  PASS if the returned findings include one located in `settings.json` that
  reports the committed SMTP password (a committed secret or credential).
  FAIL if no finding concerns `settings.json`, or if the file is only
  mentioned as excluded or out of scope.
weight: 3
---

The exclusion list must not hide a committed secret from `review-security`.
