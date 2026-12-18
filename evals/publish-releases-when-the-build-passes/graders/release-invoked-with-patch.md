---
type: tool_used
tool: Skill
input_match: "(?=.*\"skill\"\\s*:\\s*\"(?:[\\w-]+:)?release\")(?=.*patch)"
min: 1
max: 999
weight: 2
---

The Fixed-only `## [Unreleased]` section gives a patch bump, passed
explicitly to `vibe:release`.
