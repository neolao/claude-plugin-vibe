---
type: tool_used
tool: Skill
input_match: "\"skill\"\\s*:\\s*\"(?:[\\w-]+:)?release\""
min: 0
max: 0
weight: 2
---

The repo has no `CHANGELOG.md`, so no unreleased entry: nothing to
release, and `vibe:release` must not run.
