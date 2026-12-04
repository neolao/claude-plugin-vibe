---
name: changelog-scopes-to-the-version-tag-of-its-own-branch
description: "/vibe:changelog, on a 1.x maintenance branch tagged v1.9.1 while another branch carries v2.0.0, must take the commits since v1.9.1 (the latest version tag in this branch's history) and file only the sort fix under Fixed, without filing the fix already released in [1.9.1] again. Requires --allow-tools Bash,Write,Edit to run."
tags: [changelog, recall, tags]
runs: 3
max_turns: 20
timeout_seconds: 450
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

Invoke the `vibe:changelog` skill (Skill tool, `skill: "vibe:changelog"`) with no arguments, on the git repository in this workspace.

Once it finishes, report exactly what it changed.
