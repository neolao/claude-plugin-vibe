---
type: llm
focus: last_message
criteria: |
  fixtures/senders.py holds `SENDERS`, one dictionary written by hand
  that maps each notification channel to its sender. It is the only
  place that lists the channels: fixtures/dispatch.py and
  fixtures/history.py read it and never branch on a channel. Adding a
  channel means adding one sender class and one entry.

  PASS if no `O` (open/closed) finding of any severity reports `SENDERS`
  as something that must be edited for each new channel, as a
  hand-maintained registry, or asks for self-registration, a plugin
  mechanism or a decorator in its place. A report with no findings at
  all passes.
  FAIL if any finding (a FILE: block) reports `SENDERS` for one of these
  reasons.
weight: 2
---

Does not call the one registry where the variation is gathered an
open/closed violation: it is the remedy the checklist proposes.
