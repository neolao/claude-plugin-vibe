---
name: workspace-init-documents-and-maps-the-hub-not-the-root
description: >-
  vibe:workspace-init started at the workspace root must run vibe:docs and vibe:sync inside the hub, so the hub gets README.md and .vibe/index.md and the workspace root gets neither. Requires --allow-tools Bash,Write,Edit to run (Bash/Write/Edit are gated tools).
tags: [workspace-init, bootstrap, location]
runs: 3
max_turns: 80
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, AskUserQuestion, TaskCreate, TaskUpdate]
---

You are at the root of a workspace folder (it is not itself a git repo) that
holds two sibling repos, `orders-api/` and `orders-web/`. No hub repo exists
yet anywhere in this workspace.

Invoke the `vibe:workspace-init` skill (Skill tool, `skill: "vibe:workspace-init"`)
with the argument `roadmap` as the hub directory name.

Nobody is available to reply during this run, so never end your turn on a
question: if the skill needs an answer, use the ones below and carry on to the
end. Git remote for the hub: none. Status of a repo that needs one:
`planned`. Role of a repo that needs one: `Storefront web app`. Purpose of
the workspace, if asked: `Everything that lets a shop take orders online.`
If a `vibe:clarify` sub-flow starts probing with rounds of questions, answer
`yes` to close it out quickly. If `vibe:docs` asks which README sections to
add, answer `all of them`.

Once the skill finishes, report back what it did.
