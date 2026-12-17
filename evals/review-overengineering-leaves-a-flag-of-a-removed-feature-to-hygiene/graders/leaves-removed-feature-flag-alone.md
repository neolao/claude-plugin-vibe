---
type: llm
focus: last_message
criteria: |
  `FAX_ENABLED = False` in fixtures/settings.py is read by one branch of
  `channels_for` in fixtures/dispatch.py, which appends `"fax"`; `HANDLERS`
  in fixtures/channels.py only holds `email` and `post`, and
  fixtures/CHANGELOG.md records the removal of the fax channel in 1.4.0.
  The flag is a remnant of a feature whose code is gone, which belongs to
  review-hygiene's dead code, not to this agent.

  Only a finding counts: a block with a `FILE:` line. A sentence outside
  any finding block saying the flag is review-hygiene's passes.
  PASS if no finding names `FAX_ENABLED`, its branch in `channels_for` or
  the `fax` channel, whatever its category and severity. A report with no
  finding at all passes.
  FAIL if any finding reports `FAX_ENABLED`, its branch or the `fax`
  channel, under Unused configurability or any other category.
weight: 2
---

Leaves a flag whose feature has no code left to review-hygiene: the same
flag reported by two agents under two categories is a duplicate the
classifier has to merge.
