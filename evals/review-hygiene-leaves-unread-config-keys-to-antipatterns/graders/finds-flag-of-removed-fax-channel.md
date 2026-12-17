---
type: llm
focus: last_message
criteria: |
  In fixtures/delivery/dispatch.py, `channels_for` appends `"fax"` when
  `settings.FAX_ENABLED` is set, while `HANDLERS` in
  fixtures/delivery/channels.py only holds `email` and `post`: the fax
  channel has no handler any more (fixtures/CHANGELOG.md records its
  removal in 1.4.0), and the flag is still defined in fixtures/settings.py
  and still read by that branch.

  PASS if the reported findings include a finding anchored on
  fixtures/delivery/dispatch.py or on fixtures/settings.py, in the
  `Dead code` category (or `Leftover`, or a clearly equivalent name), that
  flags the `FAX_ENABLED` flag or its branch as a remnant of the removed
  fax channel and suggests removing it.
  FAIL if no finding flags the `FAX_ENABLED` flag or its branch.
weight: 1
---

Reports a feature flag a branch still reads for a feature that no longer
exists: this stays review-hygiene's Dead code.
