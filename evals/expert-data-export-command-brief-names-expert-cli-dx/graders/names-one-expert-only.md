---
type: regex
target: last_message
pattern: "expert-(ops|linux|api-rest|architecture|ui-ux|frontend-design|realtime-rendering)"
flags: i
match: not_contains
weight: 1
---

Exactly one expert is named: the caller follows one redirect, so a reply
that also lists `expert-linux` or `expert-ops` leaves it nothing to launch
with certainty.
