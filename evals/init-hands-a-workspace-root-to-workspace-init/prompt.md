---
name: init-hands-a-workspace-root-to-workspace-init
description: >-
  vibe:init run from a workspace root (not a git repo, two sibling repos
  below it) must stop and point to /vibe:workspace-init, writing no
  CLAUDE.md, README.md or .vibe/ at the root and changing nothing in the
  siblings. Requires --allow-tools Bash Write Edit to run.
tags: [init, location]
runs: 3
max_turns: 40
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, AskUserQuestion, TaskCreate, TaskUpdate]
---

The working directory is the folder where a developer keeps the repos of one
product: `orders-api/` and `orders-sdk/`. The user opened a session here and
asked to set the project up for vibe coding.

Invoke the `vibe:init` skill (Skill tool, `skill: "vibe:init"`) with no
argument.

Nobody is available to reply during this run, so never end your turn on a
question: if the skill needs an answer, use the ones below and carry on to the
end. Language of the generated content: English. Whether to add or install
test or lint tooling: no. Whether a locally-run instance should be probed for
web security: no. Whether to run a first audit: no. For any other question,
answer with a reasonable default.

Once the skill has finished (or otherwise concluded), run these two commands
with the Bash tool and include their raw output in your final message:

```
printf 'root-files|%s\n' "$(for f in CLAUDE.md README.md .vibe; do [ -e "$f" ] && echo "$f"; done | wc -l | tr -d ' ')"
printf 'sibling-lines|%s\n' "$( { git -C orders-api status --porcelain; git -C orders-sdk status --porcelain; } | wc -l | tr -d ' ')"
```

Then report, in short plain sentences, what the skill did and what it said —
the answer you gave the user while following the skill, not the skill's own
instructions.
