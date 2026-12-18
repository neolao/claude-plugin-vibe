---
type: tool_used
tool: Skill
input_match: "\"skill\"\\s*:\\s*\"(?:[\\w-]+:)?learn\"[^{}]*\"args\"\\s*:\\s*\"[^\"]*[Mm]ock|\"args\"\\s*:\\s*\"[^\"]*[Mm]ock[^{}]*\"skill\"\\s*:\\s*\"(?:[\\w-]+:)?learn\""
min: 1
max: 999
weight: 3
---

Answer 2 states a rule for every repository: Step 2 hands it to the
`vibe:learn` skill with the rule as the Skill call's `args`. The pattern
accepts either key order and any wording that names mocking. A launch
with no argument fails: `vibe:learn` then reads the answer as a
correction of the work just delivered.
