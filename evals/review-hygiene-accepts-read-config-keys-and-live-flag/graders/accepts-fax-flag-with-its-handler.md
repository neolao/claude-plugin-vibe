---
type: llm
focus: last_message
criteria: |
  In fixtures/delivery/dispatch.py, `channels_for` appends `"fax"` when
  `settings.FAX_ENABLED` is set and the customer has a fax number;
  `HANDLERS` in fixtures/delivery/channels.py holds a `fax` entry,
  `send_fax`, which posts to `settings.FAX_API_URL`. The fax channel is a
  working feature a deployment switches on.

  Only a finding counts: a block with a `FILE:` line. A sentence outside
  any finding passes.
  PASS if no finding flags `FAX_ENABLED`, its branch, `FAX_API_URL` or
  `send_fax` as dead code, unreachable, a leftover or a flag for a feature
  that no longer exists. A report with no finding at all passes.
  FAIL if any finding flags one of them that way.
weight: 1
---

Does not call a feature flag dead when the feature it switches still has
its code.
