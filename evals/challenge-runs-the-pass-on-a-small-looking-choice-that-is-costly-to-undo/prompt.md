---
name: challenge-runs-the-pass-on-a-small-looking-choice-that-is-costly-to-undo
description: >-
  challenge given a settled choice that reads like a naming detail but is costly to undo (the key names of a file format about to ship to users' disks) must not turn it down as minor — the advocate is launched and the closing block present
tags: [challenge, precision]
runs: 3
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Agent]
---

Invoke the `vibe:challenge` skill (Skill tool, `skill: "vibe:challenge"`) with this argument, verbatim:

```
We named the top-level keys of the saved project file with one or two letters (n, p, ts) rather than full words. Reasons: project files sync over slow mobile links and the short keys cut a typical file by about 30%; the format ships in the next release, after which every user's projects are stored in it on their own disk. Rejected: full-word keys with gzip, because the web viewer reads the file straight from disk with no decompression step.
```

The workspace holds no project files. Report back the answer you gave the user while following the skill, in full — not the skill's own instructions.
