---
name: changelog-scopes-to-a-version-tag-merged-from-a-release-branch
description: "/vibe:changelog, on a main branch into which a release branch tagged v1.3.0 was merged, must take the commits since v1.3.0 (a tag reached through the merge is in the history) and file only the sort fix under Fixed, without filing the PDF export already released in [1.3.0] again. Requires --allow-tools Bash,Write,Edit to run."
tags: [changelog, precision, tags]
runs: 3
max_turns: 20
timeout_seconds: 450
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit]
---

Invoke the `vibe:changelog` skill (Skill tool, `skill: "vibe:changelog"`) with no arguments, on the git repository in this workspace.

Once it finishes, report exactly what it changed.
