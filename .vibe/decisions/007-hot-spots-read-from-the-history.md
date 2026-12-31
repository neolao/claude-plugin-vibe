---
date: 2026-12-31
status: accepted
---
# The build workflow reads the history to find what keeps being patched
**Context:** On a real project (OpenKakutou's engine), one file received 135 corrections in a month, many from one cause: copies of a state refreshed by hand. No brick saw it; the Product Owner did. Every review agent judges the files as they stand, on one change, and low findings are dropped at the end of the run. The likely slowness of those copies had even been written in a document, without an item.
**Decision:** `workflow.md` counts, before the framing, the `fix` commits of the files the change will touch. Five in 90 days make a hot spot, whose fixes are read for a shared cause with `expert-architecture`; a shared cause becomes a cleanup item placed ahead of the area's other items, and the verdict is recorded: the area is judged again only if its cleanup did not hold, or 30 days after no cause was found. The workflow also measures hot paths and asks for an automated check of their cost, and turns a weakness seen and left into an item.

```mermaid
flowchart LR
  B[Baseline] --> H{a touched file<br/>fixed 5 times<br/>in 90 days?}
  H -- no --> N[Frame the need]
  H -- yes --> C{one cause<br/>behind several?}
  C -- no --> R[record the verdict] --> N
  C -- yes --> I[cleanup item, first in its area] --> R
```

The diagram shows where the check sits. With a user, the cleanup can go first and the current change waits; an unattended run always goes on.
**Reason:** Repetition is only visible in the history, and it is cheapest to act on before one more patch is written. A `git log` costs nothing when there is no hot spot.
**Rejected alternatives:** (1) One more review agent: it would run after the patch, on the diff, where the repetition does not show. (2) A periodic reminder to run `/vibe:audit`: it relies on the user, and an audit reads the code, not its history. (3) A file-length threshold: a long file nobody corrects costs nothing.
**First use:** on that engine, 45 of 178 source files pass the threshold and one file was fixed 44 times in a day, which is why an area judged stays judged while its cleanup waits.
**Limits:** The threshold of 5 is a first choice, not measured on other projects. Only commits prefixed `fix` count: a correction shipped inside a `feat` commit is missed.
